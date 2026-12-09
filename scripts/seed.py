from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
models=[]
for i,(name,provider,vals,inp,out) in enumerate([('Claude · Demo','Anthropic',[92,94,95,93],8,40),('GPT · Demo','OpenAI',[90,92,91,92],5,25),('Gemini · Demo','Google',[89,90,90,89],3,15),('Qwen · Demo','Alibaba',[81,84,84,82],.7,3),('DeepSeek · Demo','DeepSeek',[80,86,81,79],.3,1.2),('Kimi · Demo','Moonshot',[79,82,85,80],.6,2.5)]):
 models.append(dict(id=f't{i}',name=name,provider=provider,type='文本',scores=dict(zip(['综合推理','编程','写作','Agent'],vals)),prices={'input':inp,'output':out},released=None))
for i,(name,p,t,s,v) in enumerate([('GPT Image · Demo','OpenAI','图像',{'文生图':95,'图片编辑':96},.08),('Nano Banana · Demo','Google','图像',{'文生图':92,'图片编辑':94},.05),('Seedream · Demo','ByteDance','图像',{'文生图':90,'图片编辑':88},.035),('FLUX · Demo','Black Forest Labs','图像',{'文生图':86,'图片编辑':85},.03),('Veo · Demo','Google','视频',{'文生视频':95,'图生视频':93},3.2),('Kling · Demo','Kuaishou','视频',{'文生视频':91,'图生视频':94},1.6),('Seedance · Demo','ByteDance','视频',{'文生视频':93,'图生视频':93},2.6),('Wan · Demo','Alibaba','视频',{'文生视频':89,'图生视频':89},.8),('Voice A · Demo','示例厂商','语音',{'语音合成':95},None),('Music A · Demo','示例厂商','音乐',{'音乐生成':93},None)]):
 models.append(dict(id=f'm{i}',name=name,provider=p,type=t,scores=s,prices={'unit':v},released=None))
dates=['2026-11-18','2026-11-25','2026-12-02','2026-12-09']
shots=[]
for idx,date in enumerate(dates):
 mm=json.loads(json.dumps(models))
 for j,m in enumerate(mm):
  m['scores']={k:v-max(0,(3-idx)*(1+j%3)) for k,v in m['scores'].items()}
 shots.append(dict(date=date,mode='demo',method='模拟指数 · 非真实评测',models=mm,releases=[{'date':date,'title':'示例：新图像模型上线','provider':'示例厂商','description':'展示新版本、发布日期和来源字段，不代表实际发布。'},{'date':date,'title':'示例：API 调价','provider':'示例厂商','description':'展示价格变化通知，不代表实际调价。'}] if idx==3 else []))
(root/'data'/'snapshots.json').write_text(json.dumps(shots,ensure_ascii=False,indent=2),encoding='utf8')
(root/'data'/'snapshots.js').write_text('window.RADAR_SNAPSHOTS = '+json.dumps(shots,ensure_ascii=False)+';',encoding='utf8')
