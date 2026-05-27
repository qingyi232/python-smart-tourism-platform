import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import create_app, db
from sqlalchemy import text

app = create_app()
lines = []
lines.append('-- travel_platform 数据库导出')
lines.append('-- 使用方法: mysql -uroot -p < travel_platform.sql')
lines.append('')
lines.append('CREATE DATABASE IF NOT EXISTS `travel_platform` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;')
lines.append('USE `travel_platform`;')
lines.append('SET NAMES utf8mb4;')
lines.append('SET FOREIGN_KEY_CHECKS = 0;')
lines.append('')

with app.app_context():
    table_order = [
        'users', 'scenic_spots', 'hotels', 'foods',
        'travel_notes', 'comments', 'orders', 'feedbacks',
        'user_behaviors', 'favorites', 'itineraries', 'itinerary_items'
    ]
    for tname in table_order:
        try:
            result = db.session.execute(text(f'SHOW CREATE TABLE `{tname}`'))
            row = result.fetchone()
            lines.append(f'DROP TABLE IF EXISTS `{tname}`;')
            lines.append(row[1] + ';')
            lines.append('')

            rows = db.session.execute(text(f'SELECT * FROM `{tname}`'))
            cols = list(rows.keys())
            all_rows = rows.fetchall()
            if all_rows:
                for r in all_rows:
                    vals = []
                    for v in r:
                        if v is None:
                            vals.append('NULL')
                        elif isinstance(v, bool):
                            vals.append('1' if v else '0')
                        elif isinstance(v, (int, float)):
                            vals.append(str(v))
                        else:
                            s = str(v).replace("\\", "\\\\").replace("'", "\\'")
                            vals.append(f"'{s}'")
                    lines.append(f"INSERT INTO `{tname}` VALUES ({', '.join(vals)});")
                lines.append('')
        except Exception as e:
            print(f'Warning: {tname} - {e}')

    lines.append('SET FOREIGN_KEY_CHECKS = 1;')
    lines.append('')

with open('travel_platform.sql', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print('SQL文件已生成: travel_platform.sql')
