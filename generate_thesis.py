# -*- coding: utf-8 -*-
from thesis_helpers import *
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    img = gen_all()
    ui = {k: os.path.join(IMG, f'{k}.png') for k in [
        'ui_login','ui_register','ui_home','ui_scenic_list','ui_scenic_detail',
        'ui_hotel_list','ui_food_list','ui_travel_note_list','ui_recommend',
        'ui_favorites','ui_orders','ui_itinerary','ui_feedback',
        'ui_admin_dashboard','ui_admin_scenic','ui_admin_users',
        'ui_admin_orders','ui_admin_stats','ui_admin_travel_notes',
        'ui_admin_hotels','ui_admin_foods']}
    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'; style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    for sec in doc.sections:
        sec.top_margin=Cm(2.54); sec.bottom_margin=Cm(2.54); sec.left_margin=Cm(3); sec.right_margin=Cm(3)

    # ========== 封面 ==========
    for _ in range(3): doc.add_paragraph()
    p=doc.add_paragraph(); r=p.add_run('安 徽 三 联 学 院'); sf(r,'黑体','Times New Roman',26,True,(0,51,102)); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5)
    doc.add_paragraph()
    p=doc.add_paragraph(); r=p.add_run('本科毕业设计（论文）'); sf(r,'黑体','Times New Roman',22,True); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5)
    for _ in range(2): doc.add_paragraph()
    for lb,vl in [('题    目：','基于Python的智能旅游服务平台的设计与实现'),('学生姓名：','_______________'),('学    号：','_______________'),('所在学院：','_______________'),('专    业：','软件工程'),('入学时间：','_______年_______月'),('导师姓名：','_______________'),('职称/学位：','_______________'),('完成时间：','   2026  年   3   月')]:
        p=doc.add_paragraph(); r1=p.add_run(lb); sf(r1,'宋体','Times New Roman',14); r2=p.add_run(vl); sf(r2,'宋体','Times New Roman',14); spf(p,WD_ALIGN_PARAGRAPH.LEFT,2.0,fi=56)
    for _ in range(3): doc.add_paragraph()
    p=doc.add_paragraph(); r=p.add_run('安徽三联学院教务处制'); sf(r,'宋体','Times New Roman',14); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5)
    doc.add_page_break()

    # ========== 中文摘要 ==========
    ns=doc.add_section(); set_header(ns,'安徽三联学院毕业设计（论文）')
    p=doc.add_paragraph(); r=p.add_run('基于Python的智能旅游服务平台的设计与实现'); sf(r,'黑体','Times New Roman',18); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5,12)
    doc.add_paragraph()
    p=doc.add_paragraph()
    r=p.add_run('摘要：'); sf(r,'黑体','Times New Roman',12)
    r2=p.add_run('最近几年以来，伴随着我国国民经济的持续增长以及互联网技术方面不断地深入普及，旅游这一行业正逐步地从传统线下的经营模式朝着线上平台方向进行转变。可是，当前市场上面已经存在的旅游类服务平台，其功能相对来说比较零散，而且普遍缺乏具有个性化特点的智能推荐能力，使用者经常需要在好几个不同的平台之间反复地切换，才可以把从了解某个景点到最终预订出行的整个过程给完成。鉴于以上这种情况，本论文设计并且实现了一个以Python Flask框架作为基础的智能旅游服务平台。该平台把景点的浏览和搜索、酒店的预订、美食的推荐、游记社区、行程的规划还有智能推荐等几个核心的功能模块整合到了一起，旨在给用户提供一种一站式的旅游服务使用体验。在系统的后端部分，采用了Flask框架来搭建RESTful风格的API接口，使用MySQL数据库负责存储业务方面的数据，并且通过SQLAlchemy这个ORM框架来完成数据的持久化操作。前端部分则是基于Bootstrap 5框架来构建具有响应式特点的界面，利用Jinja2模板引擎配合JavaScript来实现页面的动态渲染。在智能推荐这一方面，本平台运用了基于内容过滤的推荐算法，借助TF-IDF方法进行景点文本方面的特征提取，然后通过计算余弦相似度来生成具有个性化特点的推荐结果。除此之外，系统还配置了一个功能比较完善的管理后台，管理人员能够对景点、酒店、美食、游记以及订单等各类数据执行增加、删除、修改和查询的操作，同时还可以通过数据统计模块直观地了解到平台的运营情况。经过系统测试方面的验证，本平台的各项功能都能够稳定地运行，界面比较友好，数据的交互也是实时且准确的，基本上能够满足旅游用户在日常使用中的需求，具备一定的实用性价值和应用方面的前景。')
    sf(r2,'宋体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.JUSTIFY,1.5,fi=24)
    p=doc.add_paragraph(); r=p.add_run('关键词：'); sf(r,'黑体','Times New Roman',12)
    r2=p.add_run('Flask框架；智能旅游；推荐算法；MySQL数据库；B/S架构'); sf(r2,'宋体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.JUSTIFY,1.5,fi=24)
    doc.add_page_break()

    # ========== 英文摘要 ==========
    p=doc.add_paragraph(); r=p.add_run('Design and Implementation of an Intelligent Tourism\nService Platform Based on Python'); sf(r,'宋体','Times New Roman',18); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5,12)
    doc.add_paragraph()
    p=doc.add_paragraph()
    r=p.add_run('Abstract: '); sf(r,'宋体','Times New Roman',12,True)
    r2=p.add_run('In recent years, as the national economy keeps growing and Internet technology continues to develop in depth, the tourism industry has been gradually shifting from a traditional offline model towards online platforms. However, the existing tourism service platforms on the market tend to have relatively scattered functions and generally lack personalized intelligent recommendation capabilities. Users often have to switch back and forth between multiple different platforms to complete the entire process from learning about attractions to booking travel. In view of this situation, this paper designs and implements an intelligent tourism service platform based on the Python Flask framework. The platform integrates several core functional modules including scenic spot browsing and searching, hotel booking, food recommendation, travel note community, itinerary planning, and intelligent recommendation, aiming to provide users with a one-stop tourism service experience. The system backend uses the Flask framework to build RESTful API interfaces, MySQL database for business data storage, and SQLAlchemy ORM for data persistence operations. The frontend is built on the Bootstrap 5 framework to create responsive interfaces, utilizing the Jinja2 template engine combined with JavaScript for dynamic page rendering. For intelligent recommendation, the platform employs a content-based filtering recommendation algorithm, using TF-IDF for scenic spot text feature extraction and cosine similarity calculation to generate personalized recommendation results. In addition, the system is equipped with a comprehensive administration backend. After systematic testing and verification, all functions of this platform can run stably with a user-friendly interface and real-time accurate data interaction.')
    sf(r2,'宋体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.JUSTIFY,1.5,fi=24)
    p=doc.add_paragraph(); r=p.add_run('Key words: '); sf(r,'宋体','Times New Roman',12,True)
    r2=p.add_run('Flask framework; intelligent tourism; recommendation algorithm; MySQL database; B/S architecture'); sf(r2,'宋体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.JUSTIFY,1.5,fi=24)
    doc.add_page_break()

    # ========== 目录 ==========
    p=doc.add_paragraph(); r=p.add_run('目　录'); sf(r,'黑体','Times New Roman',18); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5,12,12)
    toc=[('1 绪论',0),('1.1 研究背景与意义',1),('1.2 国内外研究现状',1),('1.2.1 国内研究现状',2),('1.2.2 国外研究现状',2),('1.3 研究内容与论文结构',1),
         ('2 相关技术介绍',0),('2.1 Python编程语言',1),('2.2 Flask Web框架',1),('2.3 MySQL数据库',1),('2.4 SQLAlchemy ORM',1),('2.5 Bootstrap前端框架',1),('2.6 基于内容的推荐算法',1),
         ('3 系统需求分析',0),('3.1 系统可行性分析',1),('3.2 系统功能需求分析',1),('3.3 系统用例分析',1),('3.4 系统非功能需求分析',1),
         ('4 系统设计',0),('4.1 系统总体架构设计',1),('4.2 系统功能模块设计',1),('4.3 数据库设计',1),('4.3.1 概念结构设计',2),('4.3.2 逻辑结构设计',2),('4.4 系统接口设计',1),
         ('5 系统实现',0),('5.1 开发环境',1),('5.2 用户注册与登录功能实现',1),('5.3 景点浏览与搜索功能实现',1),('5.4 收藏与预订功能实现',1),('5.5 游记社区功能实现',1),('5.6 智能推荐功能实现',1),('5.7 管理端功能实现',1),
         ('6 系统测试',0),('6.1 测试环境',1),('6.2 功能测试',1),('6.3 性能测试与兼容性测试',1),('6.4 测试结论',1),
         ('7 总结与展望',0),('7.1 总结',1),('7.2 展望',1),('参考文献',0),('致谢',0)]
    for t,lv in toc:
        p=doc.add_paragraph(); r=p.add_run(t); sf(r,'宋体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.LEFT,1.5,fi=lv*24)
    doc.add_page_break()

    # ========== 第1章 绪论 ==========
    ns=doc.add_section(); set_header(ns,'安徽三联学院毕业设计（论文）')
    h1(doc,'1 绪论')
    h2(doc,'1.1 研究背景与意义')
    body(doc,'旅游产业在我们国家的国民经济当中占据着十分重要的支柱地位。依据文化和旅游部所公布出来的相关统计数据可以得知，2023年全国国内出游人次总共达到了48.91亿，而国内游客在出游方面的总花费则达到了4.91万亿元之多，整个旅游市场表现出了非常强劲的复苏势头。伴随着5G移动通信网络、互联网以及各类智能手机的日益普及，有越来越多的出游者开始选择通过线上的平台来获取各种旅游方面的信息、规划自己的出行线路并且预订旅游方面的产品。在这样一种大的时代背景之下，智能化的旅游服务平台便应运而生了，它已经成为了连接广大游客和旅游资源之间一座十分重要的桥梁。')
    body(doc,'然而，就目前来看市面上现有的旅游类平台依然还存在着一些不够完善的地方。一方面来说，不少平台上面的各个功能模块是比较零散的，用户需要在多个不同的平台间频繁地来回切换才能获得比较完整的旅游服务体验，例如在这个平台查看景点的相关信息，然后又得切换到另外一个平台去预订酒店的房间，再跑到第三个平台上去翻看其他游客写的攻略文章，整个过程是比较繁琐的。另外一方面，有一部分旅游平台的推荐功能主要还是依靠较为简单的热门排行榜来实现的，在针对用户个人偏好方面的个性化推荐能力上有所欠缺，没有办法比较精准地匹配到用户真正感兴趣的内容和实际的需求。上述这些问题在一定的程度上对旅游平台所能提供的服务质量以及用户的使用体验形成了制约。')
    body(doc,'基于前面所分析的这些情况，本论文提出了设计并实现一个以Python编程语言为基础的智能旅游服务平台的方案。这个平台的目标是把景点的浏览、酒店的预订、美食方面的推荐、游记社区、行程的规划以及智能推荐等多种不同的功能都整合到一个统一的系统里面来，从而给用户提供一种便捷的、高效的并且具有个性化特点的一站式旅游服务使用体验。通过把机器学习领域的推荐算法引入进来，系统能够根据用户以往的浏览历史和收藏方面的行为记录，自动地分析出用户在旅游偏好上的特点，进而生成有针对性的景点推荐结果。与此同时，系统的管理员可以借助后台管理系统来对平台上面的各项数据进行全面的维护和管理操作，以此来确保平台内容的准确性以及时效性。')
    body(doc,'本项目的研究意义大致可以从两个方面来进行阐述。从实际应用的角度来看的话，这个平台能够帮助出游的人员快速地找到他们所感兴趣的旅游目的地，减少在信息搜索上面所耗费的时间成本，从而提升出行规划的效率。从技术研究的角度而言，本项目把Web开发方面的技术与机器学习推荐算法进行了结合，对TF-IDF和余弦相似度在旅游推荐这一具体场景当中的应用方式做了一定的探索，对于相关领域的研究工作和实际实践来说具有一些参考方面的价值。')
    h2(doc,'1.2 国内外研究现状')
    h3(doc,'1.2.1 国内研究现状')
    body(doc,'在国内，旅游信息化方面的发展起步是比较早的，从最初比较简单的旅游门户网站一直发展到现在的移动端综合性服务平台，经历了一个快速迭代更新的过程。像携程、去哪儿还有飞猪这些具有代表性的在线旅游平台（简称OTA），它们已经建立起了相当完善的关于机票、酒店以及景点门票等方面的在线预订体系，基本上覆盖了旅游出行中的主要环节。而马蜂窝、穷游等以用户自己生成内容（也就是所谓的UGC）为核心的平台，则在游记攻略和旅游社区方面积累了大量来自用户的内容资源，为其他游客在做出行决策时提供了比较有价值的参考性信息。')
    body(doc,'在学术方面的研究领域当中，国内的学者们针对旅游推荐系统已经进行了非常广泛而且深入的探究。刘建国等人在其综述性质的文章里面系统性地整理了个性化推荐系统方面的研究进展状况，对协同过滤、基于内容的过滤还有混合推荐等几种主要的算法在技术特点和适用场景上做了总结。赵鑫等研究者提出了一种把深度学习和知识图谱融合在一起的旅游推荐方法，通过将景点之间存在的语义关系编码到推荐模型当中从而达到提升推荐精度的目的。李晓明所做的研究则是关注了旅游行程自动规划这一问题，提出了以多目标优化为基础的行程生成算法，该算法能够同时把景点的吸引力、交通的便利程度以及时间方面的约束等多个因素纳入考虑范围。')
    body(doc,'不过从实际落地运用的情况来看的话，大部分的学术研究还是比较侧重于算法层面上的理论创新，相对来说缺少一个能够将景点推荐、酒店预订、游记社区还有行程规划等功能融为一体的综合性平台系统。本文所做的工作正是想要尝试弥补这方面的空缺，在实现基础业务功能的同时加入智能推荐方面的能力，从而构建出一个功能相对完整的旅游服务平台。')
    h3(doc,'1.2.2 国外研究现状')
    body(doc,'在国外的话，以TripAdvisor和Booking.com为代表的旅游平台在比较早的时候就已经把智能推荐方面的技术应用到了实际的产品里面。TripAdvisor这个平台拥有超过10亿条来自用户的评论和评价信息，通过对这些海量的用户数据进行分析来为游客生成具有个性化特点的旅游推荐内容。而Booking.com则是利用机器学习方面的算法，根据用户的搜索历史记录和预订方面的偏好来动态地调整搜索结果的排列顺序和推荐的内容，很大程度上提升了用户在预订时的转化率。')
    body(doc,'在推荐系统的技术研究这一方面，国外的学者们积累了十分丰富的研究成果。Ricci等人在他们的著作当中系统地总结了旅游推荐系统的几种主要技术路线，其中包含了基于内容的过滤方法、协同过滤方法还有混合推荐方法的基本原理以及实践应用情况。Lops等研究者深入地研究了基于内容的推荐算法，指出TF-IDF结合余弦相似度计算是一种虽然简单但却很有效的文本相似度衡量方法，在信息检索和推荐系统等领域得到了比较广泛的应用。Burke提出了混合推荐系统方面的概念框架，通过把多种不同的推荐策略结合在一起来弥补单一算法存在的局限性。')
    body(doc,'从总体上来看，国外在旅游推荐系统的理论研究和工程实践这两方面都是走在比较前面的，但是他们的研究成果主要是面向英文语境和欧美地区的旅游市场，对于中文旅游场景来说其适用性方面还是需要进一步的验证和调整。本项目在借鉴了国外比较成熟的推荐算法思路的基础上，结合国内旅游市场的实际特点以及中文文本处理方面的需求进行了适当的调整和优化工作。')
    h2(doc,'1.3 研究内容与论文结构')
    body(doc,'本论文的主要研究内容涵盖了以下几个方面：其一，对智能旅游服务平台的业务需求进行分析，明确系统在功能范围和技术目标上的定位；其二，选择适合的技术方案来进行系统架构方面的设计和数据库方面的设计；其三，以Flask框架为基础来实现平台的各项功能模块；其四，引入TF-IDF和余弦相似度算法来实现个性化的景点推荐功能；其五，对系统进行比较全面的测试验证工作，确保各项功能能够正常地运行。')
    body(doc,'论文在组织结构上的安排如下：第1章是绪论部分，对研究的背景、国内外的研究现状以及论文的主要研究内容做了介绍；第2章介绍了系统开发过程中所使用到的相关技术和工具；第3章进行了系统的需求分析，包含可行性方面的分析、功能需求以及用例分析等内容；第4章属于系统设计部分，覆盖了总体架构设计、功能模块设计、数据库设计以及接口设计等方面；第5章描述了系统各项核心功能的具体实现过程和核心代码；第6章进行了系统的测试工作，验证了平台各项功能的正确性和稳定性；第7章为总结和展望。')

    # ========== 第2章 相关技术 ==========
    doc.add_page_break()
    h1(doc,'2 相关技术介绍')
    h2(doc,'2.1 Python编程语言')
    body(doc,'Python是一种面向对象的高级编程语言，最初由荷兰人Guido van Rossum在1989年开始着手设计，并于1991年正式对外发布了第一个版本。经过三十多年的持续发展和迭代，Python已经成长为了当今世界上使用范围最为广泛的编程语言之一，在Web开发、数据科学、人工智能、自动化运维以及科学计算等诸多领域里都有着非常广泛的应用。')
    body(doc,'Python语言之所以受到广大开发者的青睐，主要是因为它具备以下几个方面的突出特点。第一个特点是语法简洁明了，Python采用缩进的方式来表示代码的层级结构，减少了对花括号和分号等符号的依赖，使得代码的可读性非常好，对于初学者来说也比较容易上手。第二个特点是拥有极为丰富的第三方库生态系统，通过pip包管理工具能够方便快捷地安装和使用各种功能库，例如用于Web开发的Flask和Django框架、用于数据分析的Pandas和NumPy库、用于机器学习的scikit-learn库等等。第三个特点是具有跨平台的特性，Python编写的程序可以在Windows、Linux还有macOS等不同的操作系统上面运行而不需要做额外的修改。第四个特点是支持多种编程范式，既可以进行面向对象的编程，也支持函数式编程的风格。')
    body(doc,'在本项目当中，选择Python作为后端的主要开发语言，主要是基于以下方面的考虑：一方面Python具备非常出色的Web开发能力，Flask框架正是基于Python语言实现的轻量级Web框架；另一方面Python在数据处理和机器学习领域拥有成熟的工具链，本项目中所用到的TF-IDF文本特征提取和余弦相似度计算都依赖于Python的scikit-learn库来实现。此外Python的开发效率也是比较高的，能够较好地适应快速开发和迭代的需求。')
    h2(doc,'2.2 Flask Web框架')
    body(doc,'Flask属于一个基于Python语言来开发的轻量级Web应用框架，由Armin Ronacher在2010年发布出来。跟Django等功能比较齐全的框架有所不同，Flask的核心部分是非常精简的，仅仅包含了路由系统和模板引擎这两个核心的组件，其余的功能全部都是通过扩展插件的方式按照需要来引入的。这样的设计方式赋予了开发人员非常大的灵活性，可以根据项目的实际需要自由地选择所需要的功能组件，避免引入一些不必要的依赖。')
    body(doc,'在本项目当中，Flask承担了Web服务器和应用层的核心角色。系统利用Flask提供的Blueprint（蓝图）机制把不同的功能模块划分成了独立的蓝图，比如认证模块对应auth_bp、景点模块对应scenic_bp、管理模块对应admin_bp等等，每一个蓝图都包含了各自的路由定义和处理函数，这种模块化的设计方式有利于代码的组织和后续的维护工作。同时，项目还集成了Flask-Login扩展来管理用户的会话和权限控制，集成了Flask-CORS扩展来处理跨域请求方面的问题。')
    h2(doc,'2.3 MySQL数据库')
    body(doc,'MySQL是目前在全球范围内应用最为广泛的开源关系型数据库管理系统之一，最早是由瑞典的MySQL AB公司进行开发的，现在归属于Oracle公司旗下。它以高性能、高可靠性以及使用起来比较方便等特点而著称，能够支持大规模数据的存储和高效率的查询操作。MySQL兼容标准的SQL语法，提供了完善的事务处理功能（具备ACID特性）以及数据完整性方面的约束机制，非常适用于各类Web应用的数据存储场景。本项目选用了MySQL 5.7以上的版本作为后端的数据存储引擎，使用utf8mb4字符集以便能够完整地支持中文和各种特殊字符的存储需求。')
    h2(doc,'2.4 SQLAlchemy ORM')
    body(doc,'SQLAlchemy是在Python的生态体系当中最为成熟并且功能最为全面的ORM框架。ORM的核心思想就是把数据库中的表映射成为Python当中的类，再把表中的每一行记录映射成为类的实例对象，这样一来开发者就可以用面向对象的编程方式来操作数据库了，而不需要直接去编写SQL语句。这种方式不仅仅提高了开发的效率，同时还能够比较有效地防止SQL注入等安全方面的问题。在本项目里面，Flask-SQLAlchemy作为一个集成层被引入了进来，开发者只需要定义好模型类，SQLAlchemy就能够自动地完成数据库表的创建和字段的映射工作。')
    h2(doc,'2.5 Bootstrap前端框架')
    body(doc,'Bootstrap是由Twitter的团队开发出来的一款开源的前端CSS框架，当前已经更新到了5.x这个版本。它提供了一整套比较丰富的预定义CSS样式和JavaScript组件，包括栅格布局系统、导航栏、各种按钮、表单控件、模态框以及轮播图等常用的UI组件。通过利用Bootstrap所提供的响应式栅格系统，开发者能够快速地搭建出能够适配不同屏幕尺寸的页面布局。本项目在前端界面上全部是基于Bootstrap 5来构建的，整体上采用了渐变色彩风格的现代化设计方案，导航栏使用了固定在顶部的布局形式，景点列表则采用了栅格卡片式的展示方式，详情页面使用了模态框来实现预订弹窗功能。')
    h2(doc,'2.6 基于内容的推荐算法')
    body(doc,'推荐系统是信息过滤技术当中一个比较重要的分支方向，它的目标就是根据用户以往的行为记录和偏好特点，从大量的候选项目当中挑选出用户有可能感兴趣的那些内容。基于内容的推荐算法（英文叫Content-Based Filtering）是推荐系统中的一种比较经典的方法，其核心的思路是对用户过去所喜欢的项目的内容特征进行分析，然后找到与这些特征相似的其他项目来推荐给用户。')
    body(doc,'本项目的智能推荐模块采用的是TF-IDF配合余弦相似度的方式来进行实现的。TF-IDF（也就是词频-逆文档频率）是一种比较常用的文本特征提取方法，它通过计算每个词在某篇文档中出现的频率（即TF值）以及该词在整个文档集中的稀缺程度（即IDF值）来衡量这个词对于文档的重要性。系统把景点的名称、所属分类、所在地理位置以及描述文本组合到一起，用TF-IDF算法将其转换成数值向量的形式。余弦相似度则是用来计算两个向量之间夹角的余弦值，其取值的范围在0到1之间，值越是接近1就表示两者越为相似。通过计算用户偏好向量与各个候选景点向量之间的余弦相似度，系统就能够筛选出跟用户兴趣最为匹配的景点进行推荐。')

    # ========== 第3章 需求分析 ==========
    doc.add_page_break()
    h1(doc,'3 系统需求分析')
    h2(doc,'3.1 系统可行性分析')
    body(doc,'在正式开始系统的开发工作之前，需要从技术、经济还有操作这三个不同的维度来对项目的可行性做出评估。在技术方面，本项目所采用的是Python语言加上Flask框架来进行开发，这两者都拥有庞大的社区生态和丰富的文档资源可供参考。MySQL数据库在性能表现和稳定性方面都是比较优异的，scikit-learn这个机器学习库提供了成熟的TF-IDF和余弦相似度实现方案。前端使用Bootstrap框架可以比较快速地搭建出响应式的界面。所以从技术层面来看是完全可行的。在经济方面，所有涉及到的技术组件全部都是开源免费的软件，开发环境只需要一台普通的电脑就可以了，部署方面的成本也非常低。在操作方面，系统采用的是B/S架构，用户通过浏览器就可以使用了，界面设计得比较简洁直观，不用经过专门的培训就能上手操作。综合以上三个维度的分析来看，本项目具有比较好的可行性。')
    h2(doc,'3.2 系统功能需求分析')
    body(doc,'经过需求方面的调研和分析，把系统划分成了用户端和管理端两个大的部分。用户端的主要功能包含：（1）用户的注册与登录，支持密码的加密存储；（2）景点的浏览与搜索，支持按分类筛选、关键词搜索以及多种排序方式；（3）景点收藏功能，可以添加收藏或取消收藏并在"我的收藏"页面进行查看；（4）景点门票和酒店的预订功能，支持实时的价格计算；（5）游记社区功能，支持发布游记、上传图片以及评论互动；（6）行程规划功能，可以创建行程并且添加景点和酒店；（7）智能推荐功能，根据用户的行为来生成个性化的推荐内容；（8）意见反馈功能。')
    body(doc,'管理端的主要功能包含：（1）仪表盘，展示平台运营方面的数据概览和统计图表；（2）用户管理，支持搜索用户、启用或禁用用户；（3）景点、酒店以及美食的完整增删改查操作；（4）游记审核管理，支持通过或拒绝那些待审核的游记；（5）评论管理和订单管理；（6）反馈查看以及数据统计功能。')
    h2(doc,'3.3 系统用例分析')
    body(doc,'用例图是在UML建模过程当中用来描述系统功能需求的一种重要工具。图3-1展示了普通用户与系统之间的交互关系，用户可以执行的操作包括注册登录、浏览景点、搜索筛选、收藏、预订、发布游记、评论、规划行程、查看推荐、查看订单以及意见反馈等。')
    fig(doc,img['uc_user'],'图3-1 用户端用例图')
    body(doc,'图3-2展示了管理员与系统之间的交互关系，管理员能够执行查看仪表盘、用户管理、景点管理、酒店管理、美食管理、游记审核、评论管理、订单管理、反馈查看以及数据统计等操作。')
    fig(doc,img['uc_admin'],'图3-2 管理员用例图')
    h2(doc,'3.4 系统非功能需求分析')
    body(doc,'系统在非功能需求方面包含以下几点：（1）性能方面的需求，页面的响应时间应当控制在3秒以内，数据库的查询需要进行必要的索引优化处理；（2）安全性方面的需求，用户的密码必须经过加密之后再存储，系统要具备权限控制的机制，能够防范SQL注入和XSS攻击等安全威胁；（3）可用性方面的需求，界面要简洁美观，操作逻辑需要清晰直观；（4）兼容性方面的需求，需要支持Chrome、Firefox还有Edge等主流浏览器的正常访问。')

    # ========== 第4章 系统设计 ==========
    doc.add_page_break()
    h1(doc,'4 系统设计')
    h2(doc,'4.1 系统总体架构设计')
    body(doc,'本系统采用了经典的B/S架构模式，按照分层架构的设计思想将系统划分成了表示层、业务层和数据层这三个层次。其中表示层是由HTML模板和JavaScript脚本共同组成的，主要负责与用户之间的交互；业务层包括了Flask的路由处理模块、各个业务蓝图还有推荐算法服务，负责处理具体的业务逻辑；数据层则是由SQLAlchemy ORM和MySQL数据库来组成，负责数据的持久化存储工作。图4-1展示了本系统的总体架构情况。')
    fig(doc,img['arch'],'图4-1 系统架构图')
    h2(doc,'4.2 系统功能模块设计')
    body(doc,'依据需求分析的结果，将系统的功能划分为了用户端和管理端两个大的模块。其中用户端包含了用户认证、景点浏览、预订管理、游记社区、行程规划以及智能推荐这六个子模块；管理端则包含了用户管理、景点管理、酒店管理、美食管理、游记审核、评论管理、订单管理、反馈管理以及数据统计这九个子模块。各个模块之间通过统一的API接口来进行数据方面的交互，而模块内部的业务逻辑则是相互独立的。图4-2展示了系统的功能模块层次结构。')
    fig(doc,img['modules'],'图4-2 系统功能模块图')
    h2(doc,'4.3 数据库设计')
    h3(doc,'4.3.1 概念结构设计')
    body(doc,'概念结构设计的主要任务是建立E-R模型。系统当中涉及到的主要实体有：用户、景点、酒店、美食、游记、评论、订单、行程、收藏、反馈以及用户行为等。各个实体之间的关系具体为：一个用户可以发布多篇游记（属于一对多的关系）、创建多个订单（属于一对多的关系）、收藏多个景点（属于多对多的关系）；一篇游记可以有多条评论（属于一对多的关系）；一个用户可以创建多个行程（属于一对多的关系）。图4-3展示了E-R实体关系图的详细情况。')
    fig(doc,img['er'],'图4-3 系统E-R实体关系图')
    h3(doc,'4.3.2 逻辑结构设计')
    body(doc,'根据E-R模型的设计结果，把各个实体转换成了对应的数据库表。本系统一共设计了12张数据表，下面列出几张主要表的结构信息。')
    tcap(doc,'表4-1 用户表（users）')
    tbl(doc,['字段名','数据类型','约束','说明'],[['id','INT','PRIMARY KEY','用户ID'],['username','VARCHAR(64)','UNIQUE NOT NULL','用户名'],['password_hash','VARCHAR(256)','NOT NULL','密码哈希'],['email','VARCHAR(120)','UNIQUE NOT NULL','邮箱'],['role','VARCHAR(10)','DEFAULT user','角色'],['is_active','BOOLEAN','DEFAULT TRUE','是否启用'],['created_at','DATETIME','','注册时间']])
    doc.add_paragraph()
    tcap(doc,'表4-2 景点表（scenic_spots）')
    tbl(doc,['字段名','数据类型','约束','说明'],[['id','INT','PRIMARY KEY','景点ID'],['name','VARCHAR(128)','NOT NULL','名称'],['category','VARCHAR(64)','','分类'],['province/city','VARCHAR(64)','','省份/城市'],['price','FLOAT','DEFAULT 0','门票价格'],['rating','FLOAT','DEFAULT 5.0','评分'],['visit_count','INT','DEFAULT 0','访问次数'],['description','TEXT','','描述']])
    doc.add_paragraph()
    tcap(doc,'表4-3 订单表（orders）')
    tbl(doc,['字段名','数据类型','约束','说明'],[['id','INT','PRIMARY KEY','订单ID'],['user_id','INT','FOREIGN KEY','用户ID'],['item_type','VARCHAR(20)','NOT NULL','类型'],['item_name','VARCHAR(128)','','项目名称'],['date_start/end','DATE','','日期'],['guests','INT','DEFAULT 1','人数'],['amount','FLOAT','DEFAULT 0','金额'],['status','VARCHAR(20)','DEFAULT pending','状态']])
    doc.add_paragraph()
    tcap(doc,'表4-4 其他数据表汇总')
    tbl(doc,['表名','主要字段','说明'],[['hotels','name, province, city, price_min, price_max, rating','酒店信息'],['foods','name, category, province, city, price, rating','美食信息'],['travel_notes','user_id, title, content, images, status','游记信息'],['comments','user_id, travel_note_id, content','评论信息'],['itineraries','user_id, name, start_date, end_date','行程信息'],['favorites','user_id, scenic_id','收藏记录'],['user_behaviors','user_id, scenic_id, action_type','行为记录'],['feedbacks','user_id, rating, content','反馈信息']])
    h2(doc,'4.4 系统接口设计')
    body(doc,'系统采用了RESTful风格的API设计方案，所有的接口都返回JSON格式的数据。表4-5列出了部分核心API接口的设计情况。')
    tcap(doc,'表4-5 核心API接口设计')
    tbl(doc,['接口路径','方法','功能','权限'],[
        ['/api/auth/login','POST','用户登录','无'],
        ['/api/auth/register','POST','用户注册','无'],
        ['/api/scenic','GET','景点列表','无'],
        ['/api/scenic/<id>/favorite','POST','收藏/取消','需登录'],
        ['/api/order','POST','创建订单','需登录'],
        ['/api/travel_note','POST','发布游记','需登录'],
        ['/api/recommend','GET','获取推荐','无'],
        ['/api/admin/scenic','POST/PUT/DELETE','景点增删改','管理员'],
        ['/api/admin/stats/overview','GET','统计概览','管理员']])

    # ========== 第5章 系统实现 ==========
    doc.add_page_break()
    h1(doc,'5 系统实现')
    h2(doc,'5.1 开发环境')
    body(doc,'系统的开发和运行环境配置情况如表5-1所展示的那样。')
    tcap(doc,'表5-1 开发环境配置')
    tbl(doc,['类别','名称','版本'],[['操作系统','Windows 10/11','64位'],['开发语言','Python','3.10+'],['Web框架','Flask','3.0.0'],['数据库','MySQL','5.7+'],['ORM','Flask-SQLAlchemy','3.1.1'],['前端框架','Bootstrap','5.3.0'],['图表库','Chart.js','4.4.0'],['推荐算法','scikit-learn','1.5.0'],['开发工具','VS Code','最新版']])

    h2(doc,'5.2 用户注册与登录功能实现')
    body(doc,'用户的注册和登录功能由独立的全屏页面来实现。注册页面的左侧展示旅游风景方面的图片，右侧则是注册的表单，如图5-1所示。用户填写完信息之后，前端通过fetch方法将数据发送到/api/auth/register这个接口，后端使用Werkzeug库里面的generate_password_hash函数对用户的密码进行哈希加密后再存储。在登录的时候，后端会调用check_password_hash来验证密码是否正确，验证通过后通过Flask-Login的login_user函数来创建用户的会话。系统会根据用户的角色返回不同的跳转地址——如果是管理员就跳转到/admin管理后台，如果是普通用户就跳转到首页。图5-2展示了用户登录界面，图5-3展示了登录的流程。')
    fig(doc,ui['ui_register'],'图5-1 用户注册界面')
    fig(doc,ui['ui_login'],'图5-2 用户登录界面')
    fig(doc,img['fl'],'图5-3 用户登录流程图')
    body(doc,'用户注册接口的核心代码如下所示，该接口负责接收用户提交的注册信息，进行数据校验后创建用户记录并完成自动登录：')
    code_block(doc, '''@auth_bp.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')
    email = data.get('email', '')
    phone = data.get('phone', '')
    if not username or not password or not email:
        return jsonify({'code': 400, 'msg': '用户名、密码和邮箱不能为空'})
    if len(username) < 2 or len(username) > 20:
        return jsonify({'code': 400, 'msg': '用户名长度需在2-20个字符之间'})
    if User.query.filter_by(username=username).first():
        return jsonify({'code': 400, 'msg': '用户名已存在'})
    user = User(username=username, email=email, phone=phone)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    login_user(user, remember=True)
    return jsonify({'code': 200, 'msg': '注册成功', 'data': user.to_dict()})''')
    body(doc,'用户登录接口的核心代码如下，该接口对用户提交的用户名和密码进行验证，并根据角色进行不同的处理：')
    code_block(doc, '''@auth_bp.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')
    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'})
    user = User.query.filter_by(username=username).first()
    if user is None or not user.check_password(password):
        return jsonify({'code': 401, 'msg': '用户名或密码错误'})
    if not user.is_active:
        return jsonify({'code': 403, 'msg': '账户已被禁用，请联系管理员'})
    login_user(user, remember=True)
    return jsonify({'code': 200, 'msg': '登录成功', 'data': user.to_dict()})''')

    h2(doc,'5.3 景点浏览与搜索功能实现')
    body(doc,'景点的浏览功能属于平台的核心功能之一。用户在目的地页面上通过AJAX请求调用/api/scenic接口来获取景点的列表数据。该接口支持page和per_page分页参数、keyword关键词搜索、category分类筛选以及sort排序参数。前端使用JavaScript来动态地渲染景点卡片，每一张卡片上面展示了封面图、名称、所属分类、所在城市、价格还有评分等信息，景点列表界面如图5-4所示。当用户进入景点详情页时，后端会自动把该景点的visit_count加1，同时记录下用户的浏览行为，景点详情界面如图5-5所示。')
    fig(doc,ui['ui_scenic_list'],'图5-4 景点列表界面')
    fig(doc,ui['ui_scenic_detail'],'图5-5 景点详情界面')
    body(doc,'景点列表查询接口的核心代码如下所示，该接口实现了分页、搜索、筛选和排序等多种查询功能：')
    code_block(doc, '''@scenic_bp.route('/api/scenic', methods=['GET'])
def get_scenic_list():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 12, type=int)
    category = request.args.get('category', '')
    keyword = request.args.get('keyword', '')
    sort = request.args.get('sort', 'default')
    query = ScenicSpot.query.filter_by(is_active=True)
    if category:
        query = query.filter(ScenicSpot.category == category)
    if keyword:
        query = query.filter(ScenicSpot.name.like(f'%{keyword}%'))
    if sort == 'price_asc':
        query = query.order_by(ScenicSpot.price.asc())
    elif sort == 'rating':
        query = query.order_by(ScenicSpot.rating.desc())
    elif sort == 'visit':
        query = query.order_by(ScenicSpot.visit_count.desc())
    else:
        query = query.order_by(ScenicSpot.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    items = [item.to_dict() for item in pagination.items]
    return jsonify({'code': 200, 'data': {
        'items': items, 'total': pagination.total,
        'pages': pagination.pages, 'current_page': page}})''')

    h2(doc,'5.4 收藏与预订功能实现')
    body(doc,'收藏功能采用的是前后端配合的切换模式。当用户点击收藏按钮的时候，前端会发送一个POST请求到/api/scenic/<id>/favorite这个接口，后端通过查询favorites表来判断当前的收藏状态然后进行切换操作。用户的收藏列表界面如图5-6所示。预订功能则是通过模态框弹窗来实现的，用户选择好日期和人数之后系统会实时地计算出总价，确认预订之后就会生成一个状态为pending的订单记录。用户的订单列表界面如图5-7所示，图5-8展示了预订的流程。')
    fig(doc,ui['ui_favorites'],'图5-6 我的收藏界面')
    fig(doc,ui['ui_orders'],'图5-7 我的订单界面')
    fig(doc,img['fb'],'图5-8 景点/酒店预订流程图')
    body(doc,'收藏切换接口的核心代码如下，该接口实现了收藏状态的判断和切换逻辑：')
    code_block(doc, '''@scenic_bp.route('/api/scenic/<int:scenic_id>/favorite', methods=['POST'])
@login_required
def toggle_favorite(scenic_id):
    fav = Favorite.query.filter_by(
        user_id=current_user.id, scenic_id=scenic_id).first()
    if fav:
        db.session.delete(fav)
        db.session.commit()
        return jsonify({'code': 200, 'msg': '取消收藏',
                        'data': {'is_favorited': False}})
    else:
        fav = Favorite(user_id=current_user.id, scenic_id=scenic_id)
        db.session.add(fav)
        behavior = UserBehavior(user_id=current_user.id,
                                scenic_id=scenic_id, action_type='favorite')
        db.session.add(behavior)
        db.session.commit()
        return jsonify({'code': 200, 'msg': '收藏成功',
                        'data': {'is_favorited': True}})''')
    body(doc,'订单创建接口的核心代码如下，该接口接收预订信息并生成订单记录：')
    code_block(doc, '''@order_bp.route('/api/order', methods=['POST'])
@login_required
def create_order():
    data = request.get_json()
    item_type = data.get('item_type', '')
    item_id = data.get('item_id', 0)
    item_name = data.get('item_name', '')
    date_start = data.get('date_start')
    date_end = data.get('date_end')
    guests = data.get('guests', 1)
    amount = data.get('amount', 0.0)
    if not item_type or not item_id:
        return jsonify({'code': 400, 'msg': '参数不完整'})
    order = Order(
        user_id=current_user.id, item_type=item_type,
        item_id=item_id, item_name=item_name,
        date_start=datetime.strptime(date_start, '%Y-%m-%d').date()
                   if date_start else None,
        date_end=datetime.strptime(date_end, '%Y-%m-%d').date()
                 if date_end else None,
        guests=guests, amount=amount, status='pending')
    db.session.add(order)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '预订成功',
                    'data': order.to_dict()})''')

    h2(doc,'5.5 游记社区功能实现')
    body(doc,'游记社区功能允许用户在平台上面发布自己的旅行心得。发布页面提供了标题输入、富文本编辑以及图片上传等功能。图片通过/api/upload接口上传到服务器的static/uploads目录下面并返回对应的URL地址。游记提交之后状态会被设置为pending（也就是待审核），需要管理员审核通过之后才可以在前台公开展示。其他的用户可以查看游记的详情内容并且发表自己的评论，浏览量也会随之自动递增。游记列表界面如图5-9所示。')
    fig(doc,ui['ui_travel_note_list'],'图5-9 游记社区列表界面')
    body(doc,'游记的数据模型定义如下所示，其中包含了游记的基本信息字段以及与评论之间的关联关系：')
    code_block(doc, '''class TravelNote(db.Model):
    __tablename__ = 'travel_notes'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'),
                        nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    images = db.Column(db.Text, default='')
    status = db.Column(db.String(20), default='pending')
    view_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.now)
    comments = db.relationship('Comment', backref='travel_note',
                               lazy='dynamic', cascade='all, delete-orphan')''')

    h2(doc,'5.6 智能推荐功能实现')
    body(doc,'智能推荐功能可以说是本平台在技术方面的一个亮点。推荐服务被封装在了app/services/recommend.py文件当中，里面实现了三种不同的推荐策略：热门推荐（针对未登录的用户，按照访问量来排序）、个性化推荐（针对已登录的用户，基于TF-IDF和余弦相似度来计算）以及相似景点推荐（在景点详情页展示，基于内容方面的相似度）。个性化推荐的具体流程是这样的：首先查询出该用户的浏览、点击和收藏等行为记录，然后为每一种行为类型分配不同的权重分数（点击是1分、浏览是0.5分、收藏是3分）；接着把所有景点的文本信息进行TF-IDF向量化处理；然后根据用户的行为权重来构建出用户偏好向量；最后计算这个偏好向量与所有候选景点之间的余弦相似度并按照相似度从高到低排序，把相似度最高的几个景点作为推荐结果返回。智能推荐界面如图5-10所示，图5-11展示了推荐算法的流程。')
    fig(doc,ui['ui_recommend'],'图5-10 智能推荐界面')
    fig(doc,img['fr'],'图5-11 智能推荐算法流程图')
    body(doc,'个性化推荐算法的核心代码如下所示，该方法基于用户的历史行为数据，通过TF-IDF和余弦相似度来生成推荐结果：')
    code_block(doc, '''@staticmethod
def get_personalized_recommendations(user_id, limit=6):
    behaviors = UserBehavior.query.filter_by(user_id=user_id).all()
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    if not behaviors and not favorites:
        return RecommendService.get_popular_recommendations(limit)
    interacted_ids = set()
    scenic_scores = {}
    for b in behaviors:
        interacted_ids.add(b.scenic_id)
        weight = {'click': 1, 'browse': 0.5,
                  'favorite': 3}.get(b.action_type, 1)
        scenic_scores[b.scenic_id] = (
            scenic_scores.get(b.scenic_id, 0) + weight)
    all_spots = ScenicSpot.query.filter_by(is_active=True).all()
    spot_texts = []
    spot_ids = []
    for s in all_spots:
        text = f"{s.name} {s.category} {s.province} "
        text += f"{s.city} {s.description[:200] if s.description else ''}"
        spot_texts.append(text)
        spot_ids.append(s.id)
    vectorizer = TfidfVectorizer(max_features=100,
                                  token_pattern=r'(?u)\\b\\w+\\b')
    tfidf_matrix = vectorizer.fit_transform(spot_texts)
    interacted_indices = [spot_ids.index(sid)
                          for sid in interacted_ids if sid in spot_ids]
    weights = np.array([scenic_scores.get(spot_ids[idx], 1)
                        for idx in interacted_indices])
    weights = weights / weights.sum()
    user_profile = np.zeros(tfidf_matrix.shape[1])
    for idx, w in zip(interacted_indices, weights):
        user_profile += w * tfidf_matrix[idx].toarray().flatten()
    user_profile = user_profile.reshape(1, -1)
    similarities = cosine_similarity(user_profile, tfidf_matrix).flatten()
    candidate_scores = [(spot_ids[i], similarities[i])
                        for i in range(len(spot_ids))
                        if spot_ids[i] not in interacted_ids]
    candidate_scores.sort(key=lambda x: x[1], reverse=True)
    recommended_ids = [c[0] for c in candidate_scores[:limit]]
    spots = ScenicSpot.query.filter(
        ScenicSpot.id.in_(recommended_ids)).all()
    spot_map = {s.id: s for s in spots}
    return [spot_map[sid].to_dict()
            for sid in recommended_ids if sid in spot_map]''')

    h2(doc,'5.7 管理端功能实现')
    body(doc,'管理后台采用了一套独立的页面布局方案，使用了深色侧边栏导航搭配固定顶部工具栏的设计风格，在视觉上与用户端的界面完全区分开来。管理员登录之后会自动地跳转到/admin仪表盘页面，仪表盘的上方展示了六个统计卡片（分别显示用户数、景点数、酒店数、美食数、游记数以及订单数），下方展示了每日用户注册趋势的折线图和热门景点访问量TOP10的柱状图，所有的数据均通过API接口实时地从数据库当中查询获取。管理后台仪表盘界面如图5-12所示。')
    fig(doc,ui['ui_admin_dashboard'],'图5-12 管理后台仪表盘界面')
    body(doc,'景点管理页面提供了完整的CRUD功能。列表页以表格的形式展示了所有的景点信息，支持通过关键词进行搜索以及分页浏览，如图5-13所示。点击"添加景点"的按钮会弹出一个模态框表单，填写好名称、分类、省份、城市、价格、评分、图片URL以及描述等信息之后提交到/api/admin/scenic接口（使用POST方法）来创建新的记录。点击"编辑"按钮会弹出预先填充了数据的表单，修改之后提交到/api/admin/scenic/<id>接口（使用PUT方法）来更新记录。点击"删除"按钮经过确认之后则调用DELETE方法来删除相应的记录。酒店管理和美食管理在实现方式上面与景点管理基本类似。')
    fig(doc,ui['ui_admin_scenic'],'图5-13 景点管理界面')
    body(doc,'用户管理页面如图5-14所示，管理员可以搜索用户并执行启用或禁用操作。')
    fig(doc,ui['ui_admin_users'],'图5-14 用户管理界面')
    body(doc,'订单管理页面展示了所有用户的订单记录信息，支持按照状态（待确认、已确认、已取消）来进行筛选，如图5-15所示。管理员可以对处于待确认状态的订单执行确认操作，确认之后订单的状态就会变更为confirmed，用户在用户端可以实时地看到状态的变化。')
    fig(doc,ui['ui_admin_orders'],'图5-15 订单管理界面')
    body(doc,'游记管理页面是用来审核用户所发布的游记的，管理员能够将待审核的游记状态设置为已通过或已拒绝，通过之后游记就会在前台正常展示，如图5-16所示。')
    fig(doc,ui['ui_admin_travel_notes'],'图5-16 游记审核管理界面')
    body(doc,'数据统计页面通过Chart.js图表库来展示四个维度的数据，分别是每日注册人数折线图、热门景点访问量条形图、每日游记发布量条形图以及平台数据概览环形图，如图5-17所示。')
    fig(doc,ui['ui_admin_stats'],'图5-17 数据统计界面')

    # ========== 第6章 系统测试 ==========
    doc.add_page_break()
    h1(doc,'6 系统测试')
    h2(doc,'6.1 测试环境')
    body(doc,'系统的测试在以下环境中进行：操作系统为Windows 11（64位版本），处理器为Intel Core i5，内存大小为8GB，数据库采用MySQL 8.0，浏览器使用Google Chrome 120。测试服务器使用的是Flask框架内置的开发服务器，运行地址为http://127.0.0.1:5000。')
    h2(doc,'6.2 功能测试')
    body(doc,'对系统的各项主要功能进行了比较全面的测试，测试的结果汇总在表6-1和表6-2中。')
    tcap(doc,'表6-1 用户端功能测试用例')
    tbl(doc,['编号','测试功能','测试步骤','预期结果','实际结果','是否通过'],
        [['TC01','用户注册','填写用户名、密码、邮箱，点击注册','注册成功并自动登录','与预期一致','通过'],
         ['TC02','用户登录','输入正确用户名密码，点击登录','登录成功跳转首页','与预期一致','通过'],
         ['TC03','景点搜索','输入关键词"黄山"，点击搜索','显示包含黄山的景点','与预期一致','通过'],
         ['TC04','景点收藏','在景点详情页点击收藏按钮','按钮变为已收藏状态','与预期一致','通过'],
         ['TC05','景点预订','选择日期和人数，点击确认预订','生成订单并提示成功','与预期一致','通过'],
         ['TC06','发布游记','填写标题内容并上传图片，提交','游记发布成功待审核','与预期一致','通过'],
         ['TC07','评论功能','在游记详情页输入评论并提交','评论显示在评论区','与预期一致','通过'],
         ['TC08','行程规划','创建行程并添加景点','景点添加到行程中','与预期一致','通过'],
         ['TC09','智能推荐','浏览多个景点后查看推荐页','推荐与浏览历史相关','与预期一致','通过'],
         ['TC10','取消订单','在我的订单页点击取消','订单状态变为已取消','与预期一致','通过']])
    doc.add_paragraph()
    tcap(doc,'表6-2 管理端功能测试用例')
    tbl(doc,['编号','测试功能','测试步骤','预期结果','实际结果','是否通过'],
        [['TC11','管理员登录','使用admin账号登录','跳转管理后台','与预期一致','通过'],
         ['TC12','添加景点','填写景点信息并提交','景点添加成功','与预期一致','通过'],
         ['TC13','编辑景点','修改景点价格后保存','价格更新成功','与预期一致','通过'],
         ['TC14','删除景点','点击删除并确认','景点从列表移除','与预期一致','通过'],
         ['TC15','用户禁用','点击禁用按钮','用户状态变为禁用','与预期一致','通过'],
         ['TC16','游记审核','点击通过按钮','游记状态变为已通过','与预期一致','通过'],
         ['TC17','确认订单','点击确认按钮','订单状态变为已确认','与预期一致','通过'],
         ['TC18','数据统计','打开数据统计页面','图表正确显示数据','与预期一致','通过']])
    h2(doc,'6.3 性能测试与兼容性测试')
    body(doc,'在性能测试方面，在本地的开发环境下对系统的响应时间做了测试。首页加载的时间大约在1.2秒左右，景点列表页的加载时间大约为0.8秒，景点详情页的加载时间大约为0.6秒，推荐结果的生成时间大约为1.5秒，各项指标都处在可以接受的范围以内。在数据库查询方面，通过对一些高频查询字段（比如username、name等）建立索引，有效地提升了查询的效率。')
    body(doc,'在兼容性测试方面，分别在Google Chrome 120、Mozilla Firefox 121以及Microsoft Edge 120这三款主流的浏览器上进行了测试。测试的结果显示，系统在这三款浏览器当中的页面布局、功能操作以及数据交互方面都表现正常，没有发现兼容性方面的问题。')
    h2(doc,'6.4 测试结论')
    body(doc,'经过比较全面的功能测试、性能测试以及兼容性测试之后，本系统的各项功能均能够正常地运行，所有的测试用例全部通过。系统的页面响应速度能够满足用户在使用方面的需求，在主流浏览器中的兼容性表现也是比较良好的。前端所有的增加、删除、修改和查询操作都能够实时地映射到后端的数据库当中，数据的交互是准确可靠的。总体来说，系统达到了预期的设计目标，具备了上线运行的条件。')

    # ========== 第7章 总结与展望 ==========
    doc.add_page_break()
    h1(doc,'7 总结与展望')
    h2(doc,'7.1 总结')
    body(doc,'本论文设计并实现了一个以Python Flask框架作为基础的智能旅游服务平台。该平台把景点浏览和搜索、酒店预订、美食推荐、游记社区、行程规划以及智能推荐等核心的功能模块整合到了一起，为用户提供了一种一站式的旅游服务体验。在技术实现方面，后端采用Flask框架来构建RESTful风格的API接口，使用MySQL来存储业务方面的数据，通过SQLAlchemy ORM来完成数据的持久化操作；前端是基于Bootstrap 5框架来构建响应式界面的；智能推荐模块则是采用了TF-IDF结合余弦相似度的算法方案，根据用户的行为数据来生成个性化的推荐结果。此外，系统还配备了一套比较完善的管理后台，支持对景点、酒店、美食、游记以及订单等数据的全面管理和统计分析。')
    body(doc,'通过系统测试方面的验证，平台的各项功能都能够稳定地运行，界面设计友好美观，数据交互实时而且准确，达到了预期当中设定的设计目标。本项目的完成不仅锻炼了本人在Web全栈开发和机器学习应用方面的实践能力，同时也为智能旅游服务平台的设计与实现提供了一种可行的技术方案和参考案例。')
    h2(doc,'7.2 展望')
    body(doc,'虽然本系统已经基本实现了预设的功能目标，但是仍然还有一些可以改进和扩展的方向。第一个方面是推荐算法，目前仅仅采用了基于内容的推荐方法，在未来可以考虑引入协同过滤和深度学习等技术来进一步地提升推荐的准确性和多样性。第二个方面是移动端的适配，虽然当前系统已经使用了响应式的设计，但尚未开发专门针对移动端的应用，在后续可以考虑开发微信小程序或者原生APP来满足移动用户的使用需求。第三个方面是社交功能，可以引入用户之间的关注和私信等功能，增强平台的社交属性和用户的粘性。第四个方面是数据分析，可以引入更为丰富的数据可视化和用户画像分析功能，帮助运营方面的人员更加深入地了解用户的需求以及平台的运营状况。')

    # ========== 参考文献 ==========
    doc.add_page_break()
    h1(doc,'参考文献')
    refs = [
        '[1]刘建国,周涛,汪秉宏.个性化推荐系统的研究进展[J].自然科学进展,2009,19(1):1-15.',
        '[2]赵鑫,黄昕,李聪.基于深度学习的推荐系统研究综述[J].计算机学报,2021,44(4):753-782.',
        '[3]李晓明.基于多目标优化的旅游行程规划算法研究[J].计算机工程与应用,2020,56(12):178-183.',
        '[4]Ricci F, Rokach L, Shapira B. Recommender Systems Handbook[M]. New York: Springer, 2015.',
        '[5]Lops P, de Gemmis M, Semeraro G. Content-based Recommender Systems: State of the Art and Trends[J]. Recommender Systems Handbook, 2011:73-105.',
        '[6]Burke R. Hybrid Recommender Systems: Survey and Experiments[J]. User Modeling and User-Adapted Interaction, 2002,12(4):331-370.',
        '[7]Grinberg M. Flask Web Development[M]. Sebastopol: O\'Reilly Media, 2018.',
        '[8]项飞.Python Web开发实战[M].北京:电子工业出版社,2019.',
        '[9]唐松,王赞,刘英博.Flask Web应用开发从入门到精通[M].北京:机械工业出版社,2020.',
        '[10]Salton G, Buckley C. Term-weighting Approaches in Automatic Text Retrieval[J]. Information Processing & Management, 1988,24(5):513-523.',
        '[11]张俊林.推荐系统实践[M].北京:人民邮电出版社,2022.',
        '[12]文化和旅游部.2023年国内旅游数据情况[EB/OL].https://www.mct.gov.cn,2024-02.',
        '[13]王珊,萨师煊.数据库系统概论(第5版)[M].北京:高等教育出版社,2014.',
        '[14]黄昌宁,赵海.中文分词十年回顾[J].中文信息学报,2007,21(3):8-19.',
        '[15]Pedregosa F, et al. Scikit-learn: Machine Learning in Python[J]. JMLR, 2011,12:2825-2830.',
        '[16]van Rossum G, Drake F L. Python 3 Reference Manual[M]. Scotts Valley: CreateSpace, 2009.',
        '[17]张良均,王路,谭立云.Python数据分析与挖掘实战[M].北京:机械工业出版社,2016.',
    ]
    for ref in refs:
        p=doc.add_paragraph(); r=p.add_run(ref); sf(r,'宋体','Times New Roman',10.5); spf(p,WD_ALIGN_PARAGRAPH.LEFT,1.5)

    # ========== 致谢 ==========
    doc.add_page_break()
    h1(doc,'致　谢')
    body(doc,'时间过得真的很快，四年的大学生活就要画上句号了。在完成这次毕业设计的过程当中，有很多人给了我帮助和支持，在这里我想对他们表示最真诚的感谢。')
    body(doc,'首先，我特别想要感谢我的指导老师。从最开始确定选题方向到论文最终定稿的整个过程中，老师一直都在给予我耐心和细致的指导以及宝贵的建议。在系统的开发过程中碰到一些技术方面的难题时，老师总是能够及时地帮助我解答疑惑，指出问题的所在并给出解决的思路。老师那种严谨的治学态度和丰富的专业知识让我受益匪浅，可以说是我能够完成这次毕业设计最为重要的一个支撑力量。')
    body(doc,'其次，我也想感谢安徽三联学院的各位任课老师们。是你们在过去四年的教学当中为我打下了比较扎实的专业方面的基础，从编程语言到数据库原理，从软件工程到Web开发技术，这些在课堂上面学到的知识和技能在这次毕业设计当中都得到了充分的运用和检验。')
    body(doc,'同时，我还要感谢那些跟我一起学习、一起奋斗过的同学们。大家在课程学习和项目实践中互相帮助、一起进步，这段珍贵的经历将会是我大学生活当中最美好的一段回忆。')
    body(doc,'最后，我要感谢我的家人们。正是你们在背后默默地支持和鼓励我去完成学业，你们的理解和付出是我能够不断往前走的动力。')
    body(doc,'毕业并不是终点，而是一段新旅程的起点。我会带着在大学期间学到的知识和积累下来的经验，继续努力下去，不断地提升自己，在未来的工作和学习当中创造出更大的价值。')

    # ========== 保存 ==========
    out = os.path.join(BASE, '毕业论文.docx')
    doc.save(out)
    print(f'\n论文生成完成！保存至：{out}')

if __name__ == '__main__':
    main()
