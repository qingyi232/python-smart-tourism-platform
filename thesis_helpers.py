# -*- coding: utf-8 -*-
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

plt.rcParams['font.sans-serif'] = ['SimHei','Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, '_thesis_img')
os.makedirs(IMG, exist_ok=True)

def sf(run, cn='宋体', en='Times New Roman', sz=12, b=False, c=None):
    run.font.size=Pt(sz); run.bold=b; run.font.name=en
    rPr=run._element.get_or_add_rPr()
    rF=rPr.find(qn('w:rFonts'))
    if rF is None: rF=OxmlElement('w:rFonts'); rPr.insert(0,rF)
    rF.set(qn('w:eastAsia'),cn)
    if c: run.font.color.rgb=RGBColor(*c)

def spf(p,a=None,ls=1.5,sb=0,sa=0,fi=None):
    pf=p.paragraph_format
    if a is not None: pf.alignment=a
    pf.line_spacing=ls; pf.space_before=Pt(sb); pf.space_after=Pt(sa)
    if fi is not None: pf.first_line_indent=Pt(fi)

def h1(doc,t):
    p=doc.add_paragraph(); r=p.add_run(t); sf(r,'黑体','Times New Roman',16); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5,24,12); return p

def h2(doc,t):
    p=doc.add_paragraph(); r=p.add_run(t); sf(r,'黑体','Times New Roman',14); spf(p,WD_ALIGN_PARAGRAPH.LEFT,1.5,12,6); return p

def h3(doc,t):
    p=doc.add_paragraph(); r=p.add_run(t); sf(r,'黑体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.LEFT,1.5,6,3); return p

def body(doc,t):
    p=doc.add_paragraph(); r=p.add_run(t); sf(r,'宋体','Times New Roman',12); spf(p,WD_ALIGN_PARAGRAPH.JUSTIFY,1.5,fi=24); return p

def fig(doc,path,cap):
    p=doc.add_paragraph(); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5)
    r=p.add_run()
    if os.path.exists(path): r.add_picture(path,width=Cm(14))
    c=doc.add_paragraph(); r2=c.add_run(cap); sf(r2,'黑体','Times New Roman',10.5); spf(c,WD_ALIGN_PARAGRAPH.CENTER,1.5)

def tcap(doc,cap):
    p=doc.add_paragraph(); r=p.add_run(cap); sf(r,'黑体','Times New Roman',10.5); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.5)

def _set_cell_border(cell, top=None, bottom=None, start=None, end=None):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr(); tcBorders=OxmlElement('w:tcBorders')
    for name,val in [('top',top),('bottom',bottom),('start',start),('end',end)]:
        if val:
            el=OxmlElement(f'w:{name}'); el.set(qn('w:val'),val.get('val','single')); el.set(qn('w:sz'),str(val.get('sz','4'))); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'000000')
            tcBorders.append(el)
        else:
            el=OxmlElement(f'w:{name}'); el.set(qn('w:val'),'none'); el.set(qn('w:sz'),'0'); el.set(qn('w:space'),'0')
            tcBorders.append(el)
    tcPr.append(tcBorders)

def tbl(doc,hds,rows):
    t=doc.add_table(rows=1+len(rows),cols=len(hds)); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    try: t.style='Table Grid'
    except: pass
    thick={'val':'single','sz':'12'}; thin={'val':'single','sz':'6'}
    for i,h in enumerate(hds):
        c=t.rows[0].cells[i]; c.text=''; p=c.paragraphs[0]; r=p.add_run(h); sf(r,'黑体','Times New Roman',10.5); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.0); c.vertical_alignment=WD_ALIGN_VERTICAL.CENTER
        _set_cell_border(c,top=thick,bottom=thin,start=None,end=None)
    for ri,rd in enumerate(rows):
        is_last=(ri==len(rows)-1)
        for ci,v in enumerate(rd):
            c=t.rows[ri+1].cells[ci]; c.text=''; p=c.paragraphs[0]; r=p.add_run(str(v)); sf(r,'宋体','Times New Roman',10.5); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.0); c.vertical_alignment=WD_ALIGN_VERTICAL.CENTER
            _set_cell_border(c,top=None,bottom=thick if is_last else None,start=None,end=None)
    return t

def code_block(doc, code_text):
    p=doc.add_paragraph()
    r=p.add_run(code_text)
    sf(r,'宋体','Times New Roman',12)
    pf=p.paragraph_format; pf.line_spacing=1.5; pf.space_before=Pt(0); pf.space_after=Pt(0); pf.first_line_indent=Pt(0)
    pf.alignment=WD_ALIGN_PARAGRAPH.LEFT
    return p

def set_header(sec,txt):
    hdr=sec.header; hdr.is_linked_to_previous=False; p=hdr.paragraphs[0]; p.text=''; r=p.add_run(txt); sf(r,'宋体','Times New Roman',10.5); spf(p,WD_ALIGN_PARAGRAPH.CENTER,1.0)
    pPr=p._element.get_or_add_pPr(); pBdr=OxmlElement('w:pBdr'); bt=OxmlElement('w:bottom')
    bt.set(qn('w:val'),'single'); bt.set(qn('w:sz'),'6'); bt.set(qn('w:space'),'1'); bt.set(qn('w:color'),'000000')
    pBdr.append(bt); pPr.append(pBdr)

# ===== 图表生成 =====
def _box(ax,x,y,w,h,t,c=None,fs=11):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.08",facecolor='white',edgecolor='black',lw=1.2))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,fontweight='bold',color='black')
def _arr(ax,x1,y1,x2,y2):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color='black',lw=1.5))

def gen_architecture():
    f,ax=plt.subplots(figsize=(12,8)); ax.set_xlim(0,12); ax.set_ylim(0,9); ax.axis('off')
    def darr(ax,x1,y1,x2,y2):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='<->',color='black',lw=1.3))
    # 表示层
    ax.add_patch(plt.Rectangle((0.3,7.0),11.4,1.5,fill=False,edgecolor='black',lw=1,ls='--'))
    ax.text(11.5,8.3,'表示层',fontsize=10,color='black',ha='center')
    _box(ax,2,7.3,3.5,0.8,'用户端浏览器',fs=11)
    _box(ax,6.5,7.3,3.5,0.8,'管理端浏览器',fs=11)
    ax.text(3.75,7.15,'HTML/CSS/JS',fontsize=8,color='black',ha='center')
    ax.text(8.25,7.15,'HTML/CSS/JS',fontsize=8,color='black',ha='center')
    # 业务层
    ax.add_patch(plt.Rectangle((0.3,3.5),11.4,3.0,fill=False,edgecolor='black',lw=1,ls='--'))
    ax.text(11.5,6.3,'业务层',fontsize=10,color='black',ha='center')
    _box(ax,3.5,5.6,5,0.7,'Flask Web框架',fs=12)
    _box(ax,0.8,4.3,2.8,0.6,'Jinja2模板引擎',fs=9)
    _box(ax,4.1,4.3,3.8,0.6,'路由分发(Blueprint)',fs=9)
    _box(ax,8.4,4.3,2.8,0.6,'推荐服务(sklearn)',fs=9)
    # 业务层内部连线
    ax.plot([3.5,2.2],[5.6,4.9],color='black',lw=1); ax.plot([6,6],[5.6,4.9],color='black',lw=1); ax.plot([8.5,9.8],[5.6,4.9],color='black',lw=1)
    # 数据层
    ax.add_patch(plt.Rectangle((0.3,0.5),11.4,2.5,fill=False,edgecolor='black',lw=1,ls='--'))
    ax.text(11.5,2.8,'数据层',fontsize=10,color='black',ha='center')
    _box(ax,1.5,1.8,4,0.7,'SQLAlchemy ORM',fs=11)
    _box(ax,6.5,1.8,4,0.7,'MySQL数据库',fs=11)
    # 层间箭头：表示层 <-> 业务层
    darr(ax,3.75,7.3,4.8,6.35)
    darr(ax,8.25,7.3,7.2,6.35)
    ax.text(3.5,6.9,'HTTP请求/响应',fontsize=7,color='black')
    ax.text(8.3,6.9,'HTTP请求/响应',fontsize=7,color='black')
    # 业务层 -> 数据层
    _arr(ax,6,4.3,4.5,2.55)
    ax.text(4.6,3.5,'调用ORM',fontsize=7,color='black')
    _arr(ax,9.8,4.3,9.5,2.55)
    ax.text(9.6,3.5,'查询数据',fontsize=7,color='black')
    # ORM -> MySQL
    _arr(ax,5.5,2.15,6.5,2.15)
    ax.text(5.7,2.4,'SQL操作',fontsize=7,color='black')
    plt.tight_layout(); p=os.path.join(IMG,'arch.png'); plt.savefig(p,dpi=150,bbox_inches='tight',facecolor='white'); plt.close(); return p

def _usecase(ax,cases,title,color=None,ecolor=None,actor_name='',yrange=(1.0,8.8)):
    ax.axis('off')
    ax.plot([1.2],[5],marker='o',markersize=14,color='black')
    ax.plot([1.2,1.2],[4.6,3.8],color='black',lw=2)
    ax.plot([0.7,1.2,1.7],[4.3,4.5,4.3],color='black',lw=2)
    ax.plot([0.8,1.2,1.6],[3.3,3.8,3.3],color='black',lw=2)
    ax.text(1.2,3.0,actor_name,ha='center',fontsize=10,fontweight='bold',color='black')
    ax.add_patch(plt.Rectangle((2.8,0.5),6.5,8.5,fill=False,edgecolor='black',lw=2))
    ax.text(6,9.2,title,ha='center',fontsize=12,fontweight='bold',color='black')
    ys=np.linspace(yrange[1],yrange[0],len(cases))
    for c,y in zip(cases,ys):
        ax.add_patch(mpatches.Ellipse((6,y),3.5,0.55,facecolor='white',edgecolor='black',lw=1.5))
        ax.text(6,y,c,ha='center',va='center',fontsize=9,color='black')
        ax.plot([1.7,4.25],[4.2,y],color='black',lw=0.7,ls='--')

def gen_uc_user():
    f,ax=plt.subplots(figsize=(10,8)); ax.set_xlim(0,10); ax.set_ylim(0,10)
    cases=['用户注册与登录','浏览景点信息','搜索与筛选','收藏景点','预订景点门票','预订酒店','发布游记','评论游记','规划行程','查看智能推荐','查看我的订单','意见反馈']
    _usecase(ax,cases,'智能旅游服务平台（用户端）',actor_name='普通用户')
    plt.tight_layout(); p=os.path.join(IMG,'uc_user.png'); plt.savefig(p,dpi=150,bbox_inches='tight',facecolor='white'); plt.close(); return p

def gen_uc_admin():
    f,ax=plt.subplots(figsize=(10,7)); ax.set_xlim(0,10); ax.set_ylim(0,10)
    cases=['查看仪表盘','用户管理','景点管理','酒店管理','美食管理','游记审核','评论管理','订单管理','反馈查看','数据统计']
    _usecase(ax,cases,'智能旅游服务平台（管理端）',actor_name='管理员')
    plt.tight_layout(); p=os.path.join(IMG,'uc_admin.png'); plt.savefig(p,dpi=150,bbox_inches='tight',facecolor='white'); plt.close(); return p

def gen_modules():
    f,ax=plt.subplots(figsize=(14,8)); ax.set_xlim(0,14); ax.set_ylim(0,8.5); ax.axis('off')
    _box(ax,4,7.3,6,0.7,'基于Python的智能旅游服务平台',fs=13)
    mods=[('用户认证',0.2),('景点浏览',2.5),('预订管理',4.8),('游记社区',7.1),('行程规划',9.4),('智能推荐',11.7)]
    for name,x in mods:
        _box(ax,x,5.8,2,0.55,name,fs=9); ax.plot([x+1,x+1],[6.35,7.3],color='black',lw=1)
    ax.plot([1.2,12.7],[7.3,7.3],color='black',lw=1)
    subs=[[('注册','登录','登出','信息修改'),0.2],
          [('景点列表','景点详情','搜索筛选','收藏功能'),2.5],
          [('创建订单','查看订单','取消订单','订单确认'),4.8],
          [('发布游记','游记列表','游记评论','图片上传'),7.1],
          [('创建行程','添加项目','删除行程'),9.4],
          [('个性化推荐','相似推荐','热门推荐'),11.7]]
    for items,bx in subs:
        for i,s in enumerate(items):
            sy=5.0-i*0.55; _box(ax,bx+0.1,sy,1.8,0.4,s,fs=7)
            ax.plot([bx+1,bx+1],[5.8,sy+0.4],color='black',lw=0.5,ls='--')
    _box(ax,0.2,1.8,4,0.55,'管理后台模块',fs=11)
    ax.plot([2.2,7],[2.35,7.3],color='black',lw=1)
    adm=['用户管理','景点管理','酒店管理','美食管理','游记审核','评论管理','订单管理','反馈管理','数据统计']
    for i,s in enumerate(adm):
        sx=0.2+i*1.5; _box(ax,sx,0.8,1.3,0.4,s,fs=7)
        ax.plot([sx+0.65,sx+0.65],[1.8,1.2],color='black',lw=0.5,ls='--')
    plt.tight_layout(); p=os.path.join(IMG,'modules.png'); plt.savefig(p,dpi=150,bbox_inches='tight',facecolor='white'); plt.close(); return p

def gen_er():
    f,ax=plt.subplots(figsize=(14,10)); ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    def ent(x,y,w,h,name,attrs):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05",facecolor='white',edgecolor='black',lw=1.5))
        ax.text(x+w/2,y+h-0.2,name,ha='center',va='center',fontsize=10,fontweight='bold',color='black')
        ax.plot([x+0.1,x+w-0.1],[y+h-0.4,y+h-0.4],color='black',lw=0.8)
        for i,a in enumerate(attrs): ax.text(x+0.15,y+h-0.65-i*0.25,a,fontsize=7,va='center',color='black')
    def rel(x1,y1,x2,y2,lb):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-',color='black',lw=1.5))
        mx,my=(x1+x2)/2,(y1+y2)/2
        ax.add_patch(plt.Polygon([[mx,my+0.2],[mx+0.4,my],[mx,my-0.2],[mx-0.4,my]],facecolor='white',edgecolor='black',lw=1))
        ax.text(mx,my,lb,ha='center',va='center',fontsize=7,fontweight='bold',color='black')
    ent(0.2,7,2.5,2.5,'用户(User)',['id (PK)','username','password_hash','email','phone','role','is_active','created_at'])
    ent(5.5,7.5,2.5,2,'景点(ScenicSpot)',['id (PK)','name, category','province, city','price, rating','visit_count','description'])
    ent(10.5,7.5,2.5,2,'酒店(Hotel)',['id (PK)','name','province, city','price_min/max','rating, phone'])
    ent(0.2,3.5,2.5,2,'订单(Order)',['id (PK)','user_id (FK)','item_type/id','amount, status','date_start/end','guests'])
    ent(5.5,3.5,2.5,2,'游记(TravelNote)',['id (PK)','user_id (FK)','title, content','images','view_count','status'])
    ent(10.5,3.5,2.5,2,'行程(Itinerary)',['id (PK)','user_id (FK)','name','start_date','end_date'])
    ent(0.2,0.5,2.5,1.5,'收藏(Favorite)',['id (PK)','user_id (FK)','scenic_id (FK)'])
    ent(5.5,0.5,2.5,1.5,'评论(Comment)',['id (PK)','user_id (FK)','note_id (FK)','content'])
    ent(10.5,0.5,2.5,1.5,'反馈(Feedback)',['id (PK)','user_id (FK)','rating, content'])
    rel(2.7,8.2,5.5,8.5,'浏览'); rel(2.7,7.5,5.5,4.5,'发布'); rel(1.45,7.0,1.45,5.5,'下单')
    rel(2.7,9.0,10.5,8.5,'预订'); rel(1.45,3.5,1.45,2.0,'收藏')
    ax.text(7,9.8,'E-R实体关系图',ha='center',fontsize=14,fontweight='bold',color='black')
    plt.tight_layout(); p=os.path.join(IMG,'er.png'); plt.savefig(p,dpi=150,bbox_inches='tight',facecolor='white'); plt.close(); return p

def _flowchart(title,steps,fname):
    """steps: list of (type, text) where type is 'oval','box','diamond','box_r' """
    f,ax=plt.subplots(figsize=(8,len(steps)*0.95+2)); ax.set_xlim(0,8); ax.set_ylim(0,len(steps)*0.95+1.5); ax.axis('off')
    top=len(steps)*0.95+0.5
    ax.text(4,top+0.7,title,ha='center',fontsize=14,fontweight='bold',color='black')
    cy=top
    for i,(tp,txt) in enumerate(steps):
        if tp=='oval':
            ax.add_patch(mpatches.Ellipse((4,cy),2.2,0.5,facecolor='white',edgecolor='black',lw=1.2))
            ax.text(4,cy,txt,ha='center',va='center',fontsize=9,color='black')
        elif tp in ('box','box_g'):
            _box(ax,2.8,cy-0.25,2.4,0.5,txt,fs=9)
        elif tp=='box_w':
            _box(ax,2.5,cy-0.25,3,0.5,txt,fs=9)
        elif tp=='diamond':
            d=plt.Polygon([[4,cy+0.35],[5.2,cy],[4,cy-0.35],[2.8,cy]],facecolor='white',edgecolor='black',lw=1.2)
            ax.add_patch(d); ax.text(4,cy,txt,ha='center',va='center',fontsize=8,color='black')
            _box(ax,6.2,cy-0.25,1.5,0.5,'否→返回',fs=8)
            ax.plot([5.2,6.2],[cy,cy],color='black',lw=1)
        if i<len(steps)-1:
            ncy=cy-0.95
            ax.annotate('',xy=(4,ncy+0.3),xytext=(4,cy-0.3),arrowprops=dict(arrowstyle='->',color='black',lw=1.2))
        cy-=0.95
    plt.tight_layout(); p=os.path.join(IMG,fname); plt.savefig(p,dpi=150,bbox_inches='tight',facecolor='white'); plt.close(); return p

def gen_flow_login():
    return _flowchart('用户登录流程图',[
        ('oval','开始'),('box','打开登录页面'),('box','输入用户名和密码'),('box','点击登录按钮'),
        ('diamond','验证用户名密码？'),('diamond','账户是否禁用？'),('diamond','是否为管理员？'),
        ('box','跳转到对应页面'),('oval','结束')],'flow_login.png')

def gen_flow_booking():
    return _flowchart('预订流程图',[
        ('oval','开始'),('box','浏览景点/酒店详情'),('box','点击立即预订'),
        ('diamond','是否已登录？'),('box','弹出预订弹窗'),('box_w','选择日期和人数/房间数'),
        ('box','系统实时计算总价'),('box','点击确认预订'),('box_g','生成订单(pending)'),('oval','结束')],'flow_booking.png')

def gen_flow_rec():
    return _flowchart('智能推荐算法流程图',[
        ('oval','开始'),('box','用户访问推荐页面'),('diamond','是否已登录？'),
        ('box','查询用户行为记录'),('diamond','有行为记录？'),('box','计算行为权重分数'),
        ('box','TF-IDF文本向量化'),('box','构建用户偏好向量'),('box_g','余弦相似度排序'),
        ('oval','返回推荐结果')],'flow_rec.png')

def gen_all():
    print('生成图表...'); d={}
    d['arch']=gen_architecture(); d['uc_user']=gen_uc_user(); d['uc_admin']=gen_uc_admin()
    d['modules']=gen_modules(); d['er']=gen_er()
    d['fl']=gen_flow_login(); d['fb']=gen_flow_booking(); d['fr']=gen_flow_rec()
    print(f'完成 {len(d)} 张图表'); return d
