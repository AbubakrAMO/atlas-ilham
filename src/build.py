import json,re,sys
from collections import Counter
D='data/'
def load(f):return json.load(open(D+f,encoding='utf-8'))
wd=json.load(open(D+'world.json.wd.json',encoding='utf-8'))
DROP={x.lower() for x in '''Tadawul flynas flyadeal PIF_en ksamofaen SPL_EN EWC_EN qiddiya_en RedSeaGlobalAR ROSHNFrontKSA SportsBlvdEn
NYCEM cmlisboa gotokyo_en HKGov chicity eEstonia GovCanada visiticeland swedense VisitMorocco motf_ae'''.split()}
TYPEFIX={'Momah_SA':'municipality','balady_gov':'municipality','Sakani':'authority'}
NOTES={'baladyatalula':'قليل النشاط منذ 2023'}
RENAME={'Australia':('السياحة الأسترالية','Tourism Australia','tourism')}
ADD=[
('emiratesrc','الهلال الأحمر الإماراتي','Emirates Red Crescent','AE','أبوظبي','health','national','campaigns,awareness',3),
('Sharjahbookauth','هيئة الشارقة للكتاب','Sharjah Book Authority','AE','الشارقة','culture','city','events,campaigns',4),
('mohapuae','وزارة الصحة ووقاية المجتمع','Ministry of Health and Prevention','AE','دبي','health','national','awareness,infographic',3),
('DEWAOfficial','هيئة كهرباء ومياه دبي','Dubai Electricity and Water Authority','AE','دبي','authority','city','campaigns,awareness,motion',4),
('uaespaceagency','وكالة الإمارات للفضاء','UAE Space Agency','AE','أبوظبي','space','national','video,3d',4),
('MBRSpaceCentre','مركز محمد بن راشد للفضاء','Mohammed bin Rashid Space Centre','AE','دبي','space','national','video,photography,3d',5),
('shjarchaeology','هيئة الشارقة للآثار','Sharjah Archaeology Authority','AE','الشارقة','culture','city','photography,video',3),
('LouvreAbuDhabi','متحف اللوفر أبوظبي','Louvre Abu Dhabi','AE','أبوظبي','culture','city','photography,video,events',5),
('sharjahart','مؤسسة الشارقة للفنون','Sharjah Art Foundation','AE','الشارقة','culture','city','photography,events',4),
('UAENMA','الهيئة الوطنية للإعلام','UAE National Media Authority','AE','أبوظبي','media','national','campaigns,video',3),
('FCSAUAE','المركز الاتحادي للتنافسية والإحصاء','Federal Competitiveness and Statistics Centre','AE','دبي','authority','national','infographic',3),
('dxb','مطارات دبي','Dubai Airports','AE','دبي','transport','city','photography,video,campaigns',4),
('Etihad_Rail','قطارات الاتحاد','Etihad Rail','AE','أبوظبي','transport','national','video,3d,urban',4),
('AmiriDiwan','الديوان الأميري','Amiri Diwan','QA','الدوحة','media','national','photography,video',4),
('moi_qatar','وزارة الداخلية القطرية','Ministry of Interior (Qatar)','QA','الدوحة','security','national','awareness,motion',3),
('QNLib','مكتبة قطر الوطنية','Qatar National Library','QA','الدوحة','culture','national','events,photography',4),
('qatarweather','الأرصاد الجوية القطرية','Qatar Meteorology Department','QA','الدوحة','environment','national','infographic,awareness',3),
('HukoomiQatar','حكومي، البوابة الإلكترونية لقطر','Hukoomi Qatar e-Government','QA','الدوحة','authority','national','infographic,motion',3),
('hiaqatar','مطار حمد الدولي','Hamad International Airport','QA','الدوحة','transport','national','photography,video,events',4),
('QF','مؤسسة قطر','Qatar Foundation','QA','الدوحة','education','national','video,campaigns,events',4),
('mpw_kw','وزارة الأشغال العامة الكويتية','Ministry of Public Works (Kuwait)','KW','الكويت','ministry','national','urban,infographic',3),
('MOInformation','وزارة الإعلام الكويتية','Ministry of Information (Kuwait)','KW','الكويت','media','national','video,events',3),
('KNLibrary','مكتبة الكويت الوطنية','National Library of Kuwait','KW','الكويت','culture','national','events',2),
('CSBkw','الإدارة المركزية للإحصاء','Central Statistical Bureau (Kuwait)','KW','الكويت','authority','national','infographic',2),
('moi_bahrain','وزارة الداخلية البحرينية','Ministry of Interior (Bahrain)','BH','المنامة','security','national','awareness,motion',3),
('bna_ar','وكالة أنباء البحرين','Bahrain News Agency','BH','المنامة','media','national','photography',2),
('iGABahrain','هيئة المعلومات والحكومة الإلكترونية','Information & eGovernment Authority','BH','المنامة','authority','national','infographic,motion',3),
('TamkeenBahrain','تمكين','Tamkeen','BH','المنامة','economy','national','campaigns,video',3),
('SHC_Oman','مدينة السلطان هيثم','Sultan Haitham City','OM','مسقط','giga-project','city','3d,urban,video',4),
('oaam_oman','متحف عُمان عبر الزمان','Oman Across Ages Museum','OM','منح','culture','national','photography,video',4),
('NCSIOman','المركز الوطني للإحصاء والمعلومات','National Centre for Statistics & Information','OM','مسقط','authority','national','infographic',4),
('mtcitoman','وزارة النقل والاتصالات وتقنية المعلومات','Ministry of Transport, Communications and IT (Oman)','OM','مسقط','ministry','national','infographic,urban',3),
('meraoman','وزارة الأوقاف والشؤون الدينية','Ministry of Endowments and Religious Affairs (Oman)','OM','مسقط','ministry','national','awareness',2),
('mopwh','وزارة الأشغال العامة والإسكان','Ministry of Public Works and Housing','JO','عمّان','ministry','national','urban,infographic',3),
('jo_culture','وزارة الثقافة الأردنية','Ministry of Culture (Jordan)','JO','عمّان','culture','national','events',3),
('statisticsofjo','دائرة الإحصاءات العامة','Department of Statistics (Jordan)','JO','عمّان','authority','national','infographic',3),
('ncscmjordan','المركز الوطني للأمن وإدارة الأزمات','National Center for Security and Crisis Management','JO','عمّان','security','national','awareness,infographic',3),
('RHCJO','الديوان الملكي الهاشمي','The Royal Hashemite Court','JO','عمّان','media','national','photography,video',4),
('jordanegov','الحكومة الأردنية','Government of Jordan','JO','عمّان','media','national','infographic,motion',3),
('CabinetEgy','مجلس الوزراء المصري','Cabinet of Egypt','EG','القاهرة','media','national','infographic,motion,video',4),
('TourismandAntiq','وزارة السياحة والآثار','Ministry of Tourism and Antiquities','EG','القاهرة','tourism','national','photography,video,campaigns',4),
('GrandEGMuseum','المتحف المصري الكبير','Grand Egyptian Museum','EG','الجيزة','culture','national','photography,video,3d',5),
('NMEC17','المتحف القومي للحضارة المصرية','National Museum of Egyptian Civilization','EG','القاهرة','culture','national','photography,events',4),
('egy_environment','وزارة البيئة المصرية','Ministry of Environment (Egypt)','EG','القاهرة','environment','national','awareness,infographic',3),
('mohpegypt','وزارة الصحة والسكان','Ministry of Health and Population (Egypt)','EG','القاهرة','health','national','awareness,infographic',3),
('CAPMAS_EG','الجهاز المركزي للتعبئة العامة والإحصاء','CAPMAS Egypt','EG','القاهرة','authority','national','infographic',3),
('bibalexOfficial','مكتبة الإسكندرية','Bibliotheca Alexandrina','EG','الإسكندرية','culture','city','events,photography',4),
('suezauthorityeg','هيئة قناة السويس','Suez Canal Authority','EG','الإسماعيلية','transport','national','photography,video',3),
('commune_tanger','جماعة طنجة','Commune de Tanger','MA','طنجة','municipality','city','urban,events',3),
('crtta_ma','مجلس جهة طنجة تطوان الحسيمة','Tangier-Tetouan-Al Hoceima Regional Council','MA','طنجة','municipality','regional','urban',2),
('CRFesMeknes','مجلس جهة فاس مكناس','Fez-Meknes Regional Council','MA','فاس','municipality','regional','urban',2),
('regionalconseil','مجلس جهة الشرق','Oriental Regional Council','MA','وجدة','municipality','regional','urban',2),
('NARSA_ma','الوكالة الوطنية للسلامة الطرقية','National Road Safety Agency','MA','الرباط','transport','national','awareness,campaigns,motion',4),
('equipement_eau','وزارة التجهيز والماء','Ministry of Equipment and Water','MA','الرباط','ministry','national','urban,infographic',3),
('MATUHPV','وزارة إعداد التراب الوطني والتعمير والإسكان وسياسة المدينة','Ministry of Territory Planning, Housing and City Policy','MA','الرباط','ministry','national','urban',3),
('mjcc_gov','وزارة الشباب والثقافة والتواصل','Ministry of Youth, Culture and Communication','MA','الرباط','culture','national','events,video',3),
('DGSN_MAROC','المديرية العامة للأمن الوطني','DGSN Morocco','MA','الرباط','security','national','awareness,video',3),
('hcpmaroc','المندوبية السامية للتخطيط','High Commission for Planning','MA','الرباط','authority','national','infographic',3),
('IraqiGovt','الحكومة العراقية','Government of Iraq','IQ','بغداد','media','national','photography',2),
('INA__NEWS','وكالة الأنباء العراقية','Iraqi News Agency','IQ','بغداد','media','national','photography',2),
('DiscoverTUN','الديوان الوطني التونسي للسياحة','Tunisian National Tourist Office','TN','تونس','tourism','national','photography,video',4),
('InsTunisia','المعهد الوطني للإحصاء','National Institute of Statistics (Tunisia)','TN','تونس','authority','national','infographic',2),
('DGPC_CNI','الحماية المدنية الجزائرية','Algerian Civil Protection','DZ','الجزائر','security','national','awareness,video',3),
('MeteoAlgerie_','الديوان الوطني للأرصاد الجوية','National Meteorological Office (Algeria)','DZ','الجزائر','environment','national','infographic,awareness',2),
('AlgeriePolice','الشرطة الجزائرية','Algerian Police','DZ','الجزائر','security','national','awareness,video',3),
]
TYPES={'municipality','ministry','giga-project','authority','tourism','culture','transport','security','health','environment','sports','media','education','economy','space','other'}
TAGS={'motion','video','reels','infographic','photography','campaigns','events','urban','awareness','3d','illustration','humor'}
out=[];seen=set()
# handles verified on X (Dec 2026): renamed accounts, and dead/merged/hijacked ones
HFIX={'tabukm':'tabukmun','jazansa':'jazan1sa','saudimci':'MCgovSA','mlsd_sa':'HRSD_SA','humainai':'HUMAIN','mocliterature':'LPTC_MOC'}
DROP|={'saudimomrah','saudihousing','saudicustoms','alcinema_sa','riyadh_bus','gcamsa'}
def push(h,ar,en,cc,city,ty,lv,tags,st,conf,note=''):
    h=HFIX.get(h.lower(),h)
    k=h.lower()
    if k in seen or k in DROP:return
    seen.add(k)
    ty={'science':'space'}.get(ty,ty)
    if ty not in TYPES: ty='other'
    if ty=='other' and ar.startswith('وزارة'): ty='ministry'
    if ty=='other' and re.match(r'^(ال)?(هيئة|مركز|المركز|برنامج)',ar): ty='authority'
    ty=TYPEFIX.get(h,ty)
    tg=[t for t in (tags if isinstance(tags,list) else str(tags).split(',')) if t in TAGS]
    out.append([h,ar.strip(),en.strip(),cc,city or '',ty,lv or '',','.join(tg),int(st or 3),conf,NOTES.get(h,note)])
for f in ['saudi_municipal.json','saudi_gov.json','gulf.json','world.json']:
    for x in load(f):
        h=x['handle'].strip().lstrip('@')
        conf='m' if x.get('confidence')=='medium' else 'h'
        if f=='world.json' and h not in wd['found']: conf='m'
        ar,en,ty=x.get('name_ar',''),x.get('name_en',''),x.get('type','other')
        if h in RENAME: ar,en,ty=RENAME[h]
        if h=='EU_Commission': x['country']='EU'
        push(h,ar,en,x.get('country','INT'),x.get('city_ar',''),ty,x.get('level',''),x.get('tags',[]),x.get('stars',3),conf)
for a in ADD: push(*a,'h')
print(len(out),'accounts');print(Counter(r[3] for r in out).most_common())
print(Counter(r[5] for r in out).most_common());print('medium',sum(r[9]=='m' for r in out))
js=json.dumps(out,ensure_ascii=False,separators=(',',':'))
print('data bytes',len(js.encode()))
t=open('template.html',encoding='utf-8').read()
assert '/*DATA*/[]' in t and '/*AV*/{}' in t
import os
avp=D+'avatars_raw.json'   # handle -> "<id>/<hash>.<ext>" read from X list pages
raw=json.load(open(avp,encoding='utf-8')) if os.path.exists(avp) else {}
known={r[0].lower() for r in out}
import re as _re
av={}
for k,v in raw.items():
    m=_re.fullmatch(r'(\d+)/([\w-]+)\.(jpg|jpeg|png|webp)',v)
    if m and k.lower() in known: av[k.lower()]=f'https://pbs.twimg.com/profile_images/{m[1]}/{m[2]}_200x200.{m[3]}'
print('avatars',len(av))
t=t.replace('/*AV*/{}',json.dumps(av,separators=(',',':')))
open(sys.argv[1],'w',encoding='utf-8').write(t.replace('/*DATA*/[]',js))
