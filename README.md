# 基于Python的智能旅游服务平台

## 技术栈
- **后端**: Python + Flask + SQLAlchemy ORM
- **数据库**: MySQL (PyMySQL驱动)
- **前端**: Bootstrap 5 + JavaScript + Chart.js
- **推荐算法**: Scikit-learn (TF-IDF + 余弦相似度)

## 功能模块

### 前台用户系统
- 用户注册/登录
- 首页热门景点轮播推荐
- 目的地浏览（景点/美食/酒店），支持分类筛选和搜索
- 景点详情、收藏、预订
- 游记社区（发布/浏览/评论）
- 智能个性化推荐
- 行程规划工具
- 意见反馈

### 后台管理系统
- 仪表盘数据概览
- 用户管理（查看/禁用/行为查询）
- 资源管理（景点/酒店/美食增删改查）
- 内容管理（游记审核/评论管理）
- 订单管理
- 反馈管理
- 数据统计（Chart.js可视化图表）

## 快速开始

### 1. 环境准备
```bash
pip install -r requirements.txt
```

### 2. 配置数据库
在MySQL中创建数据库：
```sql
CREATE DATABASE travel_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
修改 `app/config.py` 中的数据库连接信息。

### 3. 初始化数据
```bash
python init_db.py
```

### 4. 启动项目
```bash
python run.py
```
访问 http://localhost:5000

### 默认账号
- 管理员: admin / admin123
- 普通用户: 张三 / 123456
