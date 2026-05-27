-- travel_platform 数据库导出
-- 使用方法: mysql -uroot -p < travel_platform.sql

CREATE DATABASE IF NOT EXISTS `travel_platform` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `travel_platform`;
SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL,
  `password_hash` varchar(256) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(120) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `avatar` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `role` varchar(10) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `ix_users_username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `users` VALUES (1, 'admin', 'scrypt:32768:8:1$lA9eXj7D3lCtRP5V$c3ec9892d814a863c12743c8f49ef505658418ad8df5814eecd2b597d0ae8d9969792f7702dae5fff6169146b24d6f5d196948679e7f993e03736cdbd6826b09', 'admin@travel.com', '13800000000', '/static/images/default_avatar.svg', 'admin', 1, '2026-03-04 21:54:25');
INSERT INTO `users` VALUES (2, '张三', 'scrypt:32768:8:1$xXCLDOKOhfbnkXeF$59e9e0622cb3908d7190db4f88d34f2018a6f0ea9d478e64e490668bc85036e797bbecd06ba773a4a06fbba3250a683900a30a561f87b19c064210df0b2ade23', 'user1@qq.com', '13800000001', '/static/images/default_avatar.svg', 'user', 1, '2026-02-15 21:54:24');
INSERT INTO `users` VALUES (3, '李四', 'scrypt:32768:8:1$MbNBh5Rl9FWlThac$87f57e47ae034081a5e24f551ba608b059c2f9ba8744e6a1880147db368b62c0e2565fa0946d0c902a3e63057de2aded29bcbf2bc2278d851fefce4c984db4e4', 'user2@qq.com', '13800000002', '/static/images/default_avatar.svg', 'user', 1, '2026-02-15 21:54:24');
INSERT INTO `users` VALUES (4, '王五', 'scrypt:32768:8:1$iEe7wYnT9mLZIPGq$041683a293cb558dd67156c6e4a8967966cc2559997101224bb2177d0a669fcaa79a4a9f238ef5dccd78eb54b881b6225964e24f70d0c5a2f65885f9927d05c2', 'user3@qq.com', '13800000003', '/static/images/default_avatar.svg', 'user', 1, '2026-03-03 21:54:24');
INSERT INTO `users` VALUES (5, '赵六', 'scrypt:32768:8:1$VEOaV4RvdsSR0DK6$d92bfabd7329bdb6bc877af3d74dd19136c7222619d16e57ceeeb25fc699a823916c324b20a3d368e87ba95d251255643f53a6e68e6d7a1efdde40d3bf831fbc', 'user4@qq.com', '13800000004', '/static/images/default_avatar.svg', 'user', 1, '2026-02-22 21:54:24');
INSERT INTO `users` VALUES (6, '孙七', 'scrypt:32768:8:1$VtHOZvR2dn8fleiG$f17c2a9bfcb2a031a129beee11324e1d6e5dc0812c4ea39916aaf6a623d93041551c2550f93e6f0f942f344b033e4f7b182472324a86d4ca05368eb7ba8c71b3', 'user5@qq.com', '13800000005', '/static/images/default_avatar.svg', 'user', 1, '2026-02-24 21:54:24');
INSERT INTO `users` VALUES (7, '周八', 'scrypt:32768:8:1$C6vTytTr1HXPlS9J$c362d606bdf7d53873dd6623cb89778162b9cc93e06fa47fd1d059b908ee8b2bc6f9c5ce1598f79e1460777c2b21e473ddba887cd26b712ad6fb991d77d9e1fe', 'user6@qq.com', '13800000006', '/static/images/default_avatar.svg', 'user', 1, '2026-03-01 21:54:24');
INSERT INTO `users` VALUES (8, '吴九', 'scrypt:32768:8:1$HywCZyVS4FZULwRT$bc44c0e2bbbceac43e0c7e1de719ca4cfa2887fe37360d22d9e861884c88a4d8685af0c805cb50252cd82ad8a2d5fcb8ead75c196da00240096daeb0a5ba2a05', 'user7@qq.com', '13800000007', '/static/images/default_avatar.svg', 'user', 1, '2026-02-15 21:54:25');
INSERT INTO `users` VALUES (9, '郑十', 'scrypt:32768:8:1$wCWLn7711XNfiRwu$7c19e7e7d5c7e135b23a2d91cddbbbc6416f5bae87f39918c910b0ef2b0717b271633a2846b446e2c2152fc6c488a033767fc022d018e5f562e00dc83cee23f3', 'user8@qq.com', '13800000008', '/static/images/default_avatar.svg', 'user', 1, '2026-02-25 21:54:25');

DROP TABLE IF EXISTS `scenic_spots`;
CREATE TABLE `scenic_spots` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `category` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `address` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `province` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `city` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `price` float DEFAULT NULL,
  `rating` float DEFAULT NULL,
  `image_url` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `images` text COLLATE utf8mb4_unicode_ci,
  `visit_count` int DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `ix_scenic_spots_name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `scenic_spots` VALUES (1, '西湖', '自然风光', '世界文化遗产，中国十大风景名胜之一', '西湖区', '浙江省', '杭州市', 0.0, 4.9, 'https://images.unsplash.com/photo-1501785888041-af3ef285b470?w=800&h=500&fit=crop', '', 1514, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (2, '故宫博物院', '人文古迹', '明清两代皇家宫殿，世界五大宫之首', '东城区', '北京市', '北京市', 60.0, 4.8, 'https://images.unsplash.com/photo-1584646098378-0874589d76b1?w=800&h=500&fit=crop', '', 338, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (3, '黄山', '自然风光', '以奇松怪石云海温泉四绝著称', '汤口镇', '安徽省', '黄山市', 190.0, 4.9, 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&h=500&fit=crop', '', 3890, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (4, '兵马俑', '人文古迹', '世界第八大奇迹', '临潼区', '陕西省', '西安市', 120.0, 4.7, 'https://images.unsplash.com/photo-1545569341-9eb8b30979d9?w=800&h=500&fit=crop', '', 4847, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (5, '张家界', '自然风光', '中国第一个国家森林公园', '武陵源区', '湖南省', '张家界市', 225.0, 4.8, 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800&h=500&fit=crop', '', 2269, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (6, '九寨沟', '自然风光', '世界自然遗产，以六绝著称', '九寨沟县', '四川省', '阿坝州', 169.0, 4.9, 'https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?w=800&h=500&fit=crop', '', 3342, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (7, '鼓浪屿', '海岛风情', '万国建筑博览，著名旅游胜地', '思明区', '福建省', '厦门市', 0.0, 4.6, 'https://images.unsplash.com/photo-1559494007-9f5847c49d94?w=800&h=500&fit=crop', '', 4815, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (8, '丽江古城', '人文古迹', '世界文化遗产古城', '古城区', '云南省', '丽江市', 0.0, 4.5, 'https://images.unsplash.com/photo-1528164344885-47b1492f5784?w=800&h=500&fit=crop', '', 3496, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (9, '长城八达岭', '人文古迹', '万里长城重要组成部分', '延庆区', '北京市', '北京市', 40.0, 4.7, 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=800&h=500&fit=crop', '', 3030, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (10, '泰山', '自然风光', '五岳之首天下第一山', '泰山区', '山东省', '泰安市', 115.0, 4.7, 'https://images.unsplash.com/photo-1454496522488-7a8e488e8606?w=800&h=500&fit=crop', '', 2284, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (11, '桂林漓江', '自然风光', '世界最美岩溶山水游览区', '灵川县', '广西', '桂林市', 210.0, 4.8, 'https://images.unsplash.com/photo-1537531383496-f4749b8032cf?w=800&h=500&fit=crop', '', 1995, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (12, '西塘古镇', '人文古迹', '江南水乡六大古镇之一', '嘉善县', '浙江省', '嘉兴市', 95.0, 4.4, 'https://images.unsplash.com/photo-1518173946687-92c0de5e8e0f?w=800&h=500&fit=crop', '', 4562, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (13, '峨眉山', '自然风光', '四大佛教名山之一', '峨眉山市', '四川省', '乐山市', 160.0, 4.7, 'https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=800&h=500&fit=crop', '', 1132, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (14, '布达拉宫', '人文古迹', '世界海拔最高宫殿', '城关区', '西藏', '拉萨市', 200.0, 4.9, 'https://images.unsplash.com/photo-1530789253388-582c481c54b0?w=800&h=500&fit=crop', '', 1102, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (15, '亚龙湾', '海岛风情', '天下第一湾', '吉阳区', '海南省', '三亚市', 0.0, 4.6, 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&h=500&fit=crop', '', 2989, 1, '2026-03-04 21:54:25');
INSERT INTO `scenic_spots` VALUES (16, '颐和园', '人文古迹', '中国最大皇家园林', '海淀区', '北京市', '北京市', 30.0, 4.6, 'https://images.unsplash.com/photo-1475924156734-496f6cac6ec1?w=800&h=500&fit=crop', '', 1649, 1, '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `hotels`;
CREATE TABLE `hotels` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `address` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `province` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `city` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `price_min` float DEFAULT NULL,
  `price_max` float DEFAULT NULL,
  `rating` float DEFAULT NULL,
  `image_url` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `ix_hotels_name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `hotels` VALUES (1, '杭州西湖大酒店', '西湖畔豪华酒店', '湖滨路1号', '浙江省', '杭州市', 580.0, 1200.0, 4.8, 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800&h=500&fit=crop', '0571-88888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (2, '北京王府井大饭店', '毗邻故宫', '王府井大街57号', '北京市', '北京市', 680.0, 1500.0, 4.7, 'https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=800&h=500&fit=crop', '010-65888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (3, '黄山温泉度假酒店', '黄山脚下温泉酒店', '汤口镇', '安徽省', '黄山市', 380.0, 880.0, 4.6, 'https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=800&h=500&fit=crop', '0559-55888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (4, '西安钟楼饭店', '钟楼旁', '东大街110号', '陕西省', '西安市', 420.0, 960.0, 4.5, 'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=800&h=500&fit=crop', '029-87888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (5, '三亚海棠湾酒店', '五星海滨酒店', '海棠北路', '海南省', '三亚市', 780.0, 2000.0, 4.9, 'https://images.unsplash.com/photo-1582719508461-905c673771fd?w=800&h=500&fit=crop', '0898-88888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (6, '丽江古城客栈', '古城内纳西风格', '五一街', '云南省', '丽江市', 200.0, 500.0, 4.4, 'https://images.unsplash.com/photo-1445019980597-93fa8acb246c?w=800&h=500&fit=crop', '0888-51888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (7, '厦门鹭江酒店', '眺望鼓浪屿', '鹭江道12号', '福建省', '厦门市', 450.0, 980.0, 4.6, 'https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=800&h=500&fit=crop', '0592-20888888', 1, '2026-03-04 21:54:25');
INSERT INTO `hotels` VALUES (8, '张家界森林酒店', '森林公园内', '武陵源区', '湖南省', '张家界市', 320.0, 750.0, 4.5, 'https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?w=800&h=500&fit=crop', '0744-56888888', 1, '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `foods`;
CREATE TABLE `foods` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `category` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `address` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `province` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `city` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `price` float DEFAULT NULL,
  `rating` float DEFAULT NULL,
  `image_url` varchar(256) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `ix_foods_name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `foods` VALUES (1, '西湖醋鱼', '浙菜', '杭州传统名菜', '楼外楼', '浙江省', '杭州市', 88.0, 4.7, 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (2, '北京烤鸭', '京菜', '色泽红艳肉质细嫩', '全聚德', '北京市', '北京市', 168.0, 4.8, 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (3, '臭豆腐', '湘菜', '外焦里嫩鲜香', '坡子街', '湖南省', '长沙市', 15.0, 4.5, 'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (4, '肉夹馍', '陕菜', '外酥里嫩满口留香', '回民街', '陕西省', '西安市', 12.0, 4.6, 'https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (5, '重庆火锅', '川菜', '麻辣鲜香', '解放碑', '重庆市', '重庆市', 120.0, 4.8, 'https://images.unsplash.com/photo-1476224203421-9ac39bcb3327?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (6, '过桥米线', '滇菜', '云南特色小吃', '南屏街', '云南省', '昆明市', 35.0, 4.5, 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (7, '沙茶面', '闽菜', '闽南特色美食', '中山路', '福建省', '厦门市', 25.0, 4.6, 'https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (8, '徽州毛豆腐', '徽菜', '安徽传统名菜', '屯溪老街', '安徽省', '黄山市', 30.0, 4.4, 'https://images.unsplash.com/photo-1544025162-d76694265947?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (9, '糖醋排骨', '淮扬菜', '色泽红亮酥脆', '夫子庙', '江苏省', '南京市', 58.0, 4.6, 'https://images.unsplash.com/photo-1482049016688-2d3e1b311543?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');
INSERT INTO `foods` VALUES (10, '海南鸡饭', '海南菜', '海南传统名菜', '骑楼老街', '海南省', '海口市', 35.0, 4.5, 'https://images.unsplash.com/photo-1493770348161-369560ae357d?w=800&h=500&fit=crop', 1, '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `travel_notes`;
CREATE TABLE `travel_notes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `title` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `images` text COLLATE utf8mb4_unicode_ci,
  `status` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `view_count` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `travel_notes_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `travel_notes` VALUES (1, 2, '杭州西湖三日游记', '第一天到达杭州，入住西湖边的酒店。清晨漫步苏堤，欣赏西湖十景之一的苏堤春晓。午后游览雷峰塔，登塔远眺西湖全景。傍晚在湖滨路品尝正宗的西湖醋鱼和龙井虾仁。', '', 'approved', 247, '2026-02-25 21:54:25');
INSERT INTO `travel_notes` VALUES (2, 3, '北京文化之旅', '故宫、长城、颐和园，三天的北京之旅让我感受到了中华文明的博大精深。故宫的宏伟壮观、长城的雄伟磅礴、颐和园的精巧秀丽，每一处都令人叹为观止。', '', 'approved', 289, '2026-02-13 21:54:25');
INSERT INTO `travel_notes` VALUES (3, 4, '云南丽江自由行攻略', '丽江古城的夜景真的很美，四方街的酒吧一条街热闹非凡。白天可以去玉龙雪山，坐索道到冰川公园，感受雪山的壮丽。', '', 'approved', 345, '2026-02-16 21:54:25');
INSERT INTO `travel_notes` VALUES (4, 5, '张家界奇幻之旅', '张家界的石英砂岩峰林简直就是阿凡达中哈利路亚山的原型！天门山的玻璃栈道惊险刺激，值得一去。', '', 'approved', 263, '2026-02-20 21:54:25');

DROP TABLE IF EXISTS `comments`;
CREATE TABLE `comments` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `travel_note_id` int NOT NULL,
  `content` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `travel_note_id` (`travel_note_id`),
  CONSTRAINT `comments_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `comments_ibfk_2` FOREIGN KEY (`travel_note_id`) REFERENCES `travel_notes` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `comments` VALUES (1, 6, 1, '风景太美了', '2026-03-03 21:54:25');
INSERT INTO `comments` VALUES (2, 5, 2, '感谢分享攻略', '2026-03-02 21:54:25');
INSERT INTO `comments` VALUES (3, 2, 2, '写得真好！', '2026-02-24 21:54:25');
INSERT INTO `comments` VALUES (4, 5, 3, '收藏了，下次去！', '2026-03-02 21:54:25');
INSERT INTO `comments` VALUES (5, 9, 3, '感谢分享攻略', '2026-02-24 21:54:25');
INSERT INTO `comments` VALUES (6, 8, 3, '感谢分享攻略', '2026-03-02 21:54:25');
INSERT INTO `comments` VALUES (7, 5, 4, '收藏了，下次去！', '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `orders`;
CREATE TABLE `orders` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `item_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `item_id` int NOT NULL,
  `item_name` varchar(128) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `date_start` date DEFAULT NULL,
  `date_end` date DEFAULT NULL,
  `guests` int DEFAULT NULL,
  `amount` float DEFAULT NULL,
  `status` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `orders` VALUES (1, 4, 'scenic', 7, '颐和园', '2026-04-01', NULL, 2, 60.0, 'confirmed', '2026-03-04 21:54:25');
INSERT INTO `orders` VALUES (2, 6, 'scenic', 4, '布达拉宫', '2026-04-02', NULL, 3, 190.0, 'pending', '2026-03-04 21:54:25');
INSERT INTO `orders` VALUES (3, 5, 'scenic', 11, '峨眉山', '2026-03-31', NULL, 1, 60.0, 'pending', '2026-03-04 21:54:25');
INSERT INTO `orders` VALUES (4, 8, 'scenic', 6, '西湖', '2026-03-27', NULL, 3, 40.0, 'pending', '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `feedbacks`;
CREATE TABLE `feedbacks` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `rating` int DEFAULT NULL,
  `content` text COLLATE utf8mb4_unicode_ci,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `feedbacks_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `feedbacks` VALUES (1, 7, 5, '界面美观，体验好', '2026-03-04 21:54:25');
INSERT INTO `feedbacks` VALUES (2, 3, 4, '推荐功能很准确', '2026-03-04 21:54:25');
INSERT INTO `feedbacks` VALUES (3, 2, 5, '希望增加更多景点信息', '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `user_behaviors`;
CREATE TABLE `user_behaviors` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `scenic_id` int NOT NULL,
  `action_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `scenic_id` (`scenic_id`),
  CONSTRAINT `user_behaviors_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `user_behaviors_ibfk_2` FOREIGN KEY (`scenic_id`) REFERENCES `scenic_spots` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=36 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `user_behaviors` VALUES (1, 2, 4, 'browse', '2026-02-24 21:54:25');
INSERT INTO `user_behaviors` VALUES (2, 2, 15, 'browse', '2026-02-20 21:54:25');
INSERT INTO `user_behaviors` VALUES (3, 2, 3, 'browse', '2026-02-27 21:54:25');
INSERT INTO `user_behaviors` VALUES (4, 2, 7, 'browse', '2026-02-20 21:54:25');
INSERT INTO `user_behaviors` VALUES (5, 3, 16, 'favorite', '2026-02-25 21:54:25');
INSERT INTO `user_behaviors` VALUES (6, 3, 1, 'browse', '2026-02-22 21:54:25');
INSERT INTO `user_behaviors` VALUES (7, 3, 13, 'browse', '2026-02-25 21:54:25');
INSERT INTO `user_behaviors` VALUES (8, 3, 7, 'click', '2026-02-26 21:54:25');
INSERT INTO `user_behaviors` VALUES (9, 4, 11, 'browse', '2026-02-26 21:54:25');
INSERT INTO `user_behaviors` VALUES (10, 4, 7, 'browse', '2026-02-22 21:54:25');
INSERT INTO `user_behaviors` VALUES (11, 4, 8, 'favorite', '2026-02-19 21:54:25');
INSERT INTO `user_behaviors` VALUES (12, 4, 11, 'browse', '2026-02-28 21:54:25');
INSERT INTO `user_behaviors` VALUES (13, 5, 2, 'click', '2026-02-24 21:54:25');
INSERT INTO `user_behaviors` VALUES (14, 5, 7, 'browse', '2026-02-18 21:54:25');
INSERT INTO `user_behaviors` VALUES (15, 5, 6, 'favorite', '2026-02-25 21:54:25');
INSERT INTO `user_behaviors` VALUES (16, 6, 14, 'browse', '2026-03-01 21:54:25');
INSERT INTO `user_behaviors` VALUES (17, 6, 16, 'browse', '2026-03-02 21:54:25');
INSERT INTO `user_behaviors` VALUES (18, 6, 14, 'click', '2026-02-18 21:54:25');
INSERT INTO `user_behaviors` VALUES (19, 6, 12, 'browse', '2026-02-22 21:54:25');
INSERT INTO `user_behaviors` VALUES (20, 6, 2, 'browse', '2026-02-23 21:54:25');
INSERT INTO `user_behaviors` VALUES (21, 7, 6, 'browse', '2026-02-18 21:54:25');
INSERT INTO `user_behaviors` VALUES (22, 7, 10, 'favorite', '2026-02-24 21:54:25');
INSERT INTO `user_behaviors` VALUES (23, 7, 13, 'click', '2026-02-18 21:54:25');
INSERT INTO `user_behaviors` VALUES (24, 7, 6, 'favorite', '2026-02-24 21:54:25');
INSERT INTO `user_behaviors` VALUES (25, 7, 16, 'browse', '2026-02-20 21:54:25');
INSERT INTO `user_behaviors` VALUES (26, 7, 14, 'favorite', '2026-02-26 21:54:25');
INSERT INTO `user_behaviors` VALUES (27, 7, 11, 'click', '2026-02-21 21:54:25');
INSERT INTO `user_behaviors` VALUES (28, 7, 5, 'favorite', '2026-02-18 21:54:25');
INSERT INTO `user_behaviors` VALUES (29, 8, 15, 'browse', '2026-02-18 21:54:25');
INSERT INTO `user_behaviors` VALUES (30, 8, 4, 'click', '2026-02-28 21:54:25');
INSERT INTO `user_behaviors` VALUES (31, 8, 10, 'browse', '2026-02-23 21:54:25');
INSERT INTO `user_behaviors` VALUES (32, 8, 3, 'click', '2026-02-20 21:54:25');
INSERT INTO `user_behaviors` VALUES (33, 9, 2, 'click', '2026-02-21 21:54:25');
INSERT INTO `user_behaviors` VALUES (34, 9, 5, 'favorite', '2026-02-28 21:54:25');
INSERT INTO `user_behaviors` VALUES (35, 9, 3, 'click', '2026-03-01 21:54:25');

DROP TABLE IF EXISTS `favorites`;
CREATE TABLE `favorites` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `scenic_id` int NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_user_scenic` (`user_id`,`scenic_id`),
  KEY `scenic_id` (`scenic_id`),
  CONSTRAINT `favorites_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `favorites_ibfk_2` FOREIGN KEY (`scenic_id`) REFERENCES `scenic_spots` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `favorites` VALUES (1, 2, 3, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (2, 2, 9, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (3, 2, 14, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (4, 3, 14, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (5, 3, 7, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (6, 3, 3, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (7, 4, 2, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (8, 4, 15, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (9, 4, 10, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (10, 5, 13, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (11, 5, 5, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (12, 5, 3, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (13, 6, 1, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (14, 6, 12, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (15, 6, 9, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (16, 7, 1, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (17, 7, 15, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (18, 7, 2, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (19, 8, 15, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (20, 8, 5, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (21, 8, 7, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (22, 9, 13, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (23, 9, 8, '2026-03-04 21:54:25');
INSERT INTO `favorites` VALUES (24, 9, 12, '2026-03-04 21:54:25');

DROP TABLE IF EXISTS `itineraries`;
CREATE TABLE `itineraries` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `name` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `start_date` date DEFAULT NULL,
  `end_date` date DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `itineraries_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `itinerary_items`;
CREATE TABLE `itinerary_items` (
  `id` int NOT NULL AUTO_INCREMENT,
  `itinerary_id` int NOT NULL,
  `item_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `item_id` int NOT NULL,
  `item_name` varchar(128) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `day_number` int DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `itinerary_id` (`itinerary_id`),
  CONSTRAINT `itinerary_items_ibfk_1` FOREIGN KEY (`itinerary_id`) REFERENCES `itineraries` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

SET FOREIGN_KEY_CHECKS = 1;
