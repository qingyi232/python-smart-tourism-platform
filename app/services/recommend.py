import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from app import db
from app.models import ScenicSpot, UserBehavior, Favorite


class RecommendService:

    @staticmethod
    def get_popular_recommendations(limit=6):
        spots = ScenicSpot.query.filter_by(is_active=True) \
            .order_by(ScenicSpot.visit_count.desc()).limit(limit).all()
        return [s.to_dict() for s in spots]

    @staticmethod
    def get_personalized_recommendations(user_id, limit=6):
        behaviors = UserBehavior.query.filter_by(user_id=user_id).all()
        favorites = Favorite.query.filter_by(user_id=user_id).all()

        if not behaviors and not favorites:
            return RecommendService.get_popular_recommendations(limit)

        interacted_ids = set()
        scenic_scores = {}

        for b in behaviors:
            interacted_ids.add(b.scenic_id)
            weight = {'click': 1, 'browse': 0.5, 'favorite': 3}.get(b.action_type, 1)
            scenic_scores[b.scenic_id] = scenic_scores.get(b.scenic_id, 0) + weight

        for f in favorites:
            interacted_ids.add(f.scenic_id)
            scenic_scores[f.scenic_id] = scenic_scores.get(f.scenic_id, 0) + 3

        if not interacted_ids:
            return RecommendService.get_popular_recommendations(limit)

        interacted_spots = ScenicSpot.query.filter(
            ScenicSpot.id.in_(interacted_ids),
            ScenicSpot.is_active == True
        ).all()

        if not interacted_spots:
            return RecommendService.get_popular_recommendations(limit)

        all_spots = ScenicSpot.query.filter_by(is_active=True).all()
        if len(all_spots) <= limit:
            return [s.to_dict() for s in all_spots]

        spot_texts = []
        spot_ids = []
        for s in all_spots:
            text = f"{s.name} {s.category} {s.province} {s.city} {s.description[:200] if s.description else ''}"
            spot_texts.append(text)
            spot_ids.append(s.id)

        try:
            vectorizer = TfidfVectorizer(max_features=100, token_pattern=r'(?u)\b\w+\b')
            tfidf_matrix = vectorizer.fit_transform(spot_texts)

            interacted_indices = [spot_ids.index(sid) for sid in interacted_ids if sid in spot_ids]
            if not interacted_indices:
                return RecommendService.get_popular_recommendations(limit)

            weights = []
            for idx in interacted_indices:
                sid = spot_ids[idx]
                weights.append(scenic_scores.get(sid, 1))
            weights = np.array(weights)
            weights = weights / weights.sum()

            user_profile = np.zeros(tfidf_matrix.shape[1])
            for idx, w in zip(interacted_indices, weights):
                user_profile += w * tfidf_matrix[idx].toarray().flatten()

            user_profile = user_profile.reshape(1, -1)
            similarities = cosine_similarity(user_profile, tfidf_matrix).flatten()

            candidate_scores = []
            for i, sid in enumerate(spot_ids):
                if sid not in interacted_ids:
                    score = similarities[i]
                    candidate_scores.append((sid, score))

            candidate_scores.sort(key=lambda x: x[1], reverse=True)
            recommended_ids = [c[0] for c in candidate_scores[:limit]]

            if len(recommended_ids) < limit:
                popular = ScenicSpot.query.filter(
                    ScenicSpot.is_active == True,
                    ~ScenicSpot.id.in_(interacted_ids),
                    ~ScenicSpot.id.in_(recommended_ids)
                ).order_by(ScenicSpot.visit_count.desc()).limit(limit - len(recommended_ids)).all()
                recommended_ids.extend([s.id for s in popular])

            spots = ScenicSpot.query.filter(ScenicSpot.id.in_(recommended_ids)).all()
            spot_map = {s.id: s for s in spots}
            result = [spot_map[sid].to_dict() for sid in recommended_ids if sid in spot_map]
            return result

        except Exception:
            return RecommendService.get_popular_recommendations(limit)

    @staticmethod
    def get_similar_scenic(scenic_id, limit=4):
        target = ScenicSpot.query.get(scenic_id)
        if not target:
            return []

        all_spots = ScenicSpot.query.filter_by(is_active=True).all()
        if len(all_spots) <= 1:
            return []

        spot_texts = []
        spot_ids = []
        target_idx = -1
        for i, s in enumerate(all_spots):
            text = f"{s.name} {s.category} {s.province} {s.city} {s.description[:200] if s.description else ''}"
            spot_texts.append(text)
            spot_ids.append(s.id)
            if s.id == scenic_id:
                target_idx = i

        if target_idx == -1:
            return []

        try:
            vectorizer = TfidfVectorizer(max_features=100, token_pattern=r'(?u)\b\w+\b')
            tfidf_matrix = vectorizer.fit_transform(spot_texts)

            similarities = cosine_similarity(
                tfidf_matrix[target_idx:target_idx + 1], tfidf_matrix
            ).flatten()

            scored = [(spot_ids[i], similarities[i]) for i in range(len(spot_ids)) if spot_ids[i] != scenic_id]
            scored.sort(key=lambda x: x[1], reverse=True)

            result_ids = [s[0] for s in scored[:limit]]
            spots = ScenicSpot.query.filter(ScenicSpot.id.in_(result_ids)).all()
            spot_map = {s.id: s for s in spots}
            return [spot_map[sid].to_dict() for sid in result_ids if sid in spot_map]

        except Exception:
            spots = ScenicSpot.query.filter(
                ScenicSpot.is_active == True,
                ScenicSpot.id != scenic_id,
                ScenicSpot.category == target.category
            ).limit(limit).all()
            return [s.to_dict() for s in spots]
