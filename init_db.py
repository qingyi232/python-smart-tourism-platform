import os, sys, random
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import create_app, db
from app.models import *
from seed_data import SCENIC, HOTELS, FOODS

SCENIC_IMAGES = [
    'https://images.unsplash.com/photo-1501785888041-af3ef285b470?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1584646098378-0874589d76b1?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1545569341-9eb8b30979d9?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1559494007-9f5847c49d94?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1528164344885-47b1492f5784?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1454496522488-7a8e488e8606?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1537531383496-f4749b8032cf?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1518173946687-92c0de5e8e0f?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1530789253388-582c481c54b0?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1475924156734-496f6cac6ec1?w=800&h=500&fit=crop',
]

HOTEL_IMAGES = [
    'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1582719508461-905c673771fd?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1445019980597-93fa8acb246c?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?w=800&h=500&fit=crop',
]

FOOD_IMAGES = [
    'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1476224203421-9ac39bcb3327?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1544025162-d76694265947?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1482049016688-2d3e1b311543?w=800&h=500&fit=crop',
    'https://images.unsplash.com/photo-1493770348161-369560ae357d?w=800&h=500&fit=crop',
]

def init():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()
        print('tables created')
        a = User(username='admin', email='admin@travel.com', phone='13800000000', role='admin')
        a.set_password('admin123')
        db.session.add(a)
        users = []
        for i, n in enumerate(['张三','李四','王五','赵六','孙七','周八','吴九','郑十']):
            u = User(username=n, email=f'user{i+1}@qq.com', phone=f'1380000000{i+1}',
                     created_at=datetime.now()-timedelta(days=random.randint(0,30)))
            u.set_password('123456')
            db.session.add(u); users.append(u)
        db.session.flush()
        for i, s in enumerate(SCENIC):
            db.session.add(ScenicSpot(name=s[0],category=s[1],province=s[2],city=s[3],address=s[4],
                price=s[5],rating=s[6],description=s[7],
                image_url=SCENIC_IMAGES[i],
                visit_count=random.randint(100,5000)))
        for i, h in enumerate(HOTELS):
            db.session.add(Hotel(name=h[0],province=h[1],city=h[2],address=h[3],
                price_min=h[4],price_max=h[5],rating=h[6],phone=h[7],description=h[8],
                image_url=HOTEL_IMAGES[i]))
        for i, f in enumerate(FOODS):
            db.session.add(Food(name=f[0],category=f[1],province=f[2],city=f[3],address=f[4],
                price=f[5],rating=f[6],description=f[7],
                image_url=FOOD_IMAGES[i]))
        db.session.flush()
        spots = ScenicSpot.query.all()
        for u in users:
            for _ in range(random.randint(3,8)):
                s = random.choice(spots)
                db.session.add(UserBehavior(user_id=u.id, scenic_id=s.id,
                    action_type=random.choice(['click','browse','favorite']),
                    created_at=datetime.now()-timedelta(days=random.randint(0,14))))
            fs = random.sample(spots, min(3, len(spots)))
            for s in fs:
                if not Favorite.query.filter_by(user_id=u.id, scenic_id=s.id).first():
                    db.session.add(Favorite(user_id=u.id, scenic_id=s.id))
        notes_data = [
            ('杭州西湖三日游记','第一天到达杭州，入住西湖边的酒店。清晨漫步苏堤，欣赏西湖十景之一的苏堤春晓。午后游览雷峰塔，登塔远眺西湖全景。傍晚在湖滨路品尝正宗的西湖醋鱼和龙井虾仁。'),
            ('北京文化之旅','故宫、长城、颐和园，三天的北京之旅让我感受到了中华文明的博大精深。故宫的宏伟壮观、长城的雄伟磅礴、颐和园的精巧秀丽，每一处都令人叹为观止。'),
            ('云南丽江自由行攻略','丽江古城的夜景真的很美，四方街的酒吧一条街热闹非凡。白天可以去玉龙雪山，坐索道到冰川公园，感受雪山的壮丽。'),
            ('张家界奇幻之旅','张家界的石英砂岩峰林简直就是阿凡达中哈利路亚山的原型！天门山的玻璃栈道惊险刺激，值得一去。'),
        ]
        for i, (t, c) in enumerate(notes_data):
            db.session.add(TravelNote(user_id=users[i%len(users)].id, title=t, content=c,
                status='approved', view_count=random.randint(50,500),
                created_at=datetime.now()-timedelta(days=random.randint(0,20))))
        db.session.flush()
        notes = TravelNote.query.all()
        for n in notes:
            for u in random.sample(users, random.randint(1,3)):
                db.session.add(Comment(user_id=u.id, travel_note_id=n.id,
                    content=random.choice(['写得真好！','收藏了，下次去！','风景太美了','感谢分享攻略']),
                    created_at=datetime.now()-timedelta(days=random.randint(0,10))))
        for u in random.sample(users, 4):
            db.session.add(Order(user_id=u.id, item_type='scenic',
                item_id=random.choice(spots).id, item_name=random.choice(spots).name,
                date_start=(datetime.now()+timedelta(days=random.randint(1,30))).date(),
                guests=random.randint(1,4), amount=random.choice([0,40,60,120,190]),
                status=random.choice(['pending','confirmed'])))
        for u in random.sample(users, 3):
            db.session.add(Feedback(user_id=u.id, rating=random.randint(4,5),
                content=random.choice(['平台很好用！','推荐功能很准确','界面美观，体验好','希望增加更多景点信息'])))
        db.session.commit()
        print('种子数据创建完成！')
        print('管理员: admin / admin123')
        print('用户: 张三 / 123456')

if __name__ == '__main__':
    init()
