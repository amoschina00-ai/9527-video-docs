"""Build content.js from the versioned documentation bundle. Python 3.9+, Markdown 3.7."""
from pathlib import Path, PurePosixPath
import json, zipfile, re, posixpath, sys
try:
 import markdown
except ImportError:
 sys.path.insert(0, '/tmp/9527-docs-build-deps')
 import markdown
ROOT=Path(__file__).resolve().parent
ROUTES=[
 ('quickstart','README.md','快速开始','开始接入','从创建令牌到下载第一个视频。'),
 ('skill','guides/ai.md','Skill 接入','开始接入','把完整接入规则交给你的 AI 编程工具。'),
 ('models','models/README.md','模型总览','模型指南','对比 13 个模型标识的能力与规格。'),
 ('models/minimax','models/minimax.md','MiniMax H3','模型指南','H3 与 H3-Max · 统一接口与原生协议'),
 ('models/seedance','models/seedance.md','Seedance','模型指南','2.0 / Fast / Mini / 2.5 / Flash'),
 ('models/kling4','models/kling4.md','Kling 4','模型指南','文生、首尾帧、多图参考和视频编辑'),
 ('models/wan3','models/wan3.md','Wan 3.0','模型指南','标准版与 Prime · 统一接口与原生协议'),
 ('models/happywan','models/happywan.md','HappyWan','模型指南','标准版与 Prime · 多模态参考、编辑与延长'),
 ('models/magi','models/magi.md','MAGI-2','模型指南','1080p · 图片、视频和音频参考'),
 ('compatibility','guides/compatibility.md','兼容写法','API 参考','官方原生路径与官方格式字段的准确区别。'),
 ('tasks','guides/tasks.md','异步任务与下载','API 参考','一次创建，持续查询，及时保存结果。'),
 ('examples','examples/README.md','代码示例','API 参考','cURL、Python、Node.js 与可下载请求文件。'),
 ('access','guides/access.md','认证与限流','使用指南','API 地址、令牌权限和默认技术限制。'),
 ('params','guides/params.md','参数与素材','使用指南','字段位置、素材角色和不同传法的限制。'),
 ('errors','guides/errors.md','错误码与排查','使用指南','区分请求报错、任务失败和待核对状态。'),
 ('billing','guides/billing.md','计费与退款流程','使用指南','预扣、结算、异常核对与额度退回。'),
 ('service','guides/service.md','保存与服务时效','使用指南','文件保存、生成时效和工单处理约定。'),
]
with zipfile.ZipFile(ROOT/'9527-video-api.zip') as z:
 files={n.split('/',1)[1]:z.read(n).decode('utf-8') for n in z.namelist() if not n.endswith('/') and '/' in n}
paths={p:r for r,p,*_ in ROUTES};pages=[]
for route,path,title,group,desc in ROUTES:
 raw=files[path]
 raw=re.sub(r'^版本：.*$', '更新日期：2026-12-11',raw,flags=re.M)
 def link(m):
  label,target=m.groups()
  if target.startswith(('http:','https:','mailto:')):return m.group(0)
  normalized=posixpath.normpath(posixpath.join(posixpath.dirname(path),target.split('#')[0]))
  dest=paths.get(normalized)
  if dest:return '['+label+'](#/'+dest+')'
  if normalized in files:return '['+label+'](#/download/'+normalized+')'
  return m.group(0)
 display=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,raw)
 display=re.sub(r'^# [^\n]+\n','',display,count=1)
 display=re.sub(r'^\[返回文档首页\].*\n','',display,flags=re.M)
 display=re.sub(r'^更新日期：.*\n','',display,flags=re.M)
 if route=='quickstart':
  display=re.sub(r'## 文档导航\n.*?(?=## 快速开始)','',display,flags=re.S)
  display=re.sub(r'## 版本说明\n.*','',display,flags=re.S)
 md=markdown.Markdown(extensions=['tables','fenced_code','toc'],extension_configs={'toc':{'slugify':lambda s,sep:re.sub(r'[^\w\u4e00-\u9fff]+','-',s).strip('-').lower()}})
 html=md.convert(display)
 plain=re.sub(r'<[^>]+>',' ',html)
 pages.append(dict(id=route,path=path,title=title,group=group,description=desc,html=html,markdown=raw,text=plain))
(ROOT/'content.js').write_text('window.DOCS = '+json.dumps({'pages':pages,'files':files},ensure_ascii=False)+';\n')
(ROOT/'llms-full.txt').write_text('# 9527CODE 视频 API 文档\n更新日期：2026-12-11\n\n'+'\n\n---\n\n'.join(p['markdown'] for p in pages))
print('Built',len(pages),'pages and',len(files),'downloadable sources')
