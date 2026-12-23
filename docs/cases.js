// Curated translations of public results. Each view selects rows or calculates a comparison locally.
const groups = ['Eat like a local','Hotels & dinner','Days & nights out','Getting there','On the ground'];
const cases = [];
function add(id,title,city,question,source,tools,rows,views,keywords=''){
  cases.push({id,title,city,question,source,tools:tools.split(' '),rows:rows.split(';').map(r=>r.split('|')),views,keywords});
}
const find='maps_text_search', food='meituan_restaurants', travel='Meituan Travel';
add('buns','Shanghai dumplings','East Nanjing Road · Shanghai','Find pan-fried buns near the metro. Which places do locals mention?','Meituan + RedNote','meituan_dining_location meituan_dining_deals xhs_search_notes xhs_note_comments',
'Yang’s · Bund NEO|703 m from the station|¥12;Hu Ji|788 m · 8 pieces|¥13.90;Jian Zi Sheng|779 m · shrimp buns|¥19.90;Dong Tai Xiang|Crisp, biscuit-like base|东泰祥;Xu Ji|Clean shop, good value|许记;San Liang Chun|A reader’s Pudong pick|三两春',
[['Deals','012','Yang’s has the lowest listed price. Hu Ji specifies eight pieces.'],['Under ¥15','01','Two offers fit within ¥15 and 800 m of the station.'],['Local favorites','345','Two readers praised Dong Tai Xiang in a citywide RedNote discussion.']], 'shengjian chinese food 生煎 xiaohongshu comments');
add('dali','Bai food in Dali','Dali Old Town · Yunnan','Where can two of us eat Bai food for under ¥110?','Meituan Travel',food,
'Shi Wei Yuan 拾味园|115 Nanmen Xincun · 4.6|¥34 pp;Gantong 感通一家人|132 Hongwu Rd · 4.8|¥51 pp;Duan Gongzi 段公子|56 Fu’an Lane · 4.8|¥68 pp',
[['For two','01','Gantong comes to about ¥102 for two. Shi Wei Yuan leaves ¥42 in the budget.'],['All three','012','Duan Gongzi and Gantong share a 4.8 rating. Gantong costs about ¥17 less per person.']], 'restaurants dinner local cuisine 大理');
add('halal','Halal in Xi’an','Muslim Quarter · Xi’an','Find a paomo restaurant with 清真 in its name and an easy metro approach.','Amap',find,
'Lao Jin Jia 老金家|清真炒菜 · 羊肉泡馍|Huifang;Street address|北院门216号|216 Beiyuanmen;Bell Tower metro|钟楼站 · Exit A|470 m',
[['Restaurant','012','The Huifang branch lists halal stir-fries and lamb paomo in its name.'],['Directions','21','Start at Bell Tower exit A and look for number 216 on Beiyuanmen.']], 'restaurants muslim halal options lamb soup 西安');
add('veg','Vegetarian Chengdu','Wenshu Monastery · Chengdu','Find a vegetarian lunch after visiting Wenshu Monastery.',travel,food,
'Su Zhai 素斋|Inside Xiangyuan · 2F|¥51 pp;Green Island 绿岛素食|3 Jinma St · Unit 208|¥64 pp;Yi Ye Yi Shi Jie|3 Jinma St · Unit 212|¥77 pp',
[['By price','012','Su Zhai is inside the monastery grounds and has the lowest reported spend.'],['Same building','12','Both alternatives are at 3 Jinma Street, four unit numbers apart.']], 'veggie temple restaurants 素食');
add('reviews','Read past the hype','Shanghai · RedNote','Which dumpling posts have enough discussion to be worth opening?','RedNote · SocialDataX','xhs_search_notes xhs_note_comments',
'Shanghai shengjian ranking|Debate over the top shops|184 replies;Nine classic shops|Local restaurant roundup|94 replies;Buns by the Bund|Bike ride and crab noodles|12 replies;Dong Tai Xiang|Praised for the crisp base|18 likes;Xu Ji|Praised for value|2 likes',
[['Posts','012','The ranking drew the most comments. Open the nine-shop roundup for specific recommendations.'],['Inside the roundup','34','The most-liked of these two comments singles out the crust at Dong Tai Xiang.']], 'review social comments xhs');
add('gulou','Gulou bar crawl','Drum Tower · Beijing','Pick three hutong bars. How long between stops by bike or on foot?','Meituan + Amap','meituan_restaurants maps_text_search maps_search_detail maps_direction_bicycling maps_direction_walking',
'PinkYeah|97 Gulou East St|¥32 pp;Yuan Gu|3 Shajing Hutong|¥100 pp;Peiping Machine|13 Nafu Hutong|¥111 pp;PinkYeah → Yuan Gu|1,159 m|4m 38s;Yuan Gu → Peiping|2,127 m|8m 30s;PinkYeah → Yuan Gu|474 m|6m 19s;Yuan Gu → Peiping|1,110 m|14m 48s',
[['The stops','012','Start on Gulou East Street and work south through the hutongs.'],['Bike','34','A sober ride takes 13m 08s over 3.29 km.'],['Walk','56','For cocktails, walk the 1.58 km. It adds just 7m 59s versus cycling.']], 'cocktail nightlife biking between them bars barcrawl pub crawl');
add('erhai','Cycling Lake Erhai','Dali · Yunnan','Plan a west-shore ride with sunrise, lake views and a Bai village.','Meituan + Amap','meituan_attractions maps_weather',
'Longkan Pier|Sunrise and water cypress|01;Caicun Pier|Open lake views|02;Xizhou|Bai architecture and tie-dye|03;Dec 24|Cloudy · low 4°C|20°C;Dec 25|Cloudy · low 3°C|19°C;Dec 26|Sunny · low 3°C|18°C',
[['Stops','012','Ride north from Longkan via Caicun to Xizhou. The old town is free to enter.'],['Ride weather','345','December 26 was the sunny pick, with a 15°C swing between low and high.']], 'biking bike tour cycling');
add('family','Yangshuo with kids','Yangshuo · Guangxi','What can a family do in a couple of hours among the karst peaks?','Ctrip · Wendao','ctrip_activities',
'Shiwai Taoyuan|Lake boat and folk crafts · 1–2h|From ¥50;Li River|The ¥20 banknote view · 1–3h|From ¥98;Yulong River|Hand-poled bamboo raft · 1–3h|From ¥150',
[['All activities','012','Shiwai Taoyuan combines a lake ride with crafts in the shortest time window.'],['River trips','12','The Li River option starts ¥52 lower per person.']], 'children activities rafting 桂林');
add('bund','Free Bund sights','Huangpu · Shanghai','What can I see around the Bund without buying an admission ticket?','Ctrip · Wendao','ctrip_attractions',
'The Bund|River skyline and architecture|Outdoors;Rockbund Art Museum|1932 heritage building|Reserve;Signal Tower|Weather history and river views|On site',
[['Three ideas','012','Start on the promenade. Ctrip listed free entry with reservations for the museum and tower.'],['Architecture','02','Pair a waterfront walk with the historic signal tower.']], 'attractions free museum art 外滩');
add('surf','Surf in Sanya','Houhai · Hainan','Find surf clubs and a landmark to meet friends at the pier.','Amap',find,
'Houhai Surf Club|Tenghai Community|No. 88;Xiahai 夏海|Tenghai West Village|No. 130;Houhai Surf Base|Houhai Yacht Pier|No. 1',
[['Club addresses','012','The surf base at Yacht Pier No. 1 gives the group a named meeting point.'],['Village clubs','01','Use the house numbers to distinguish the two Tenghai listings.']], 'beach ocean surfing');
const rail='rail12306_tickets';
add('train','Beat the 3 pm cutoff','Beijing South → Shanghai Hongqiao · Dec 26','Which train gets me to Shanghai by 3 pm for less?','12306',rail,
'G9|10:00 → 14:35|¥692;G11|10:03 → 14:39|¥661;G657|10:47 → 16:52|¥576;G737|11:17 → 17:22|¥576',
[['By 3 pm','01','G11 saves ¥31 in second class and arrives just four minutes later.'],['Under ¥600','23','Both later trains are ¥576. G657 gets in half an hour earlier.']], 'rail train tickets high speed');
add('upgrade','Worth the upgrade?','Beijing → Shanghai · Dec 26','How much more would first class cost on G11?','12306',rail,
'Second class|Available|¥661;First class|Available|¥1,058;Business class|Sold out|¥2,315;Second class|2 × ¥661|¥1,322;First class|2 × ¥1,058|¥2,116',
[['One adult','012','First class adds ¥397 for the same 4h 36m journey.'],['Two adults','34','The upgrade costs an extra ¥794 for two adults.']], 'seat fare comparison cabin train');
add('split','A two-minute transfer?','Beijing South → Shanghai Hongqiao · Dec 26','Do I really need to change trains at Nanjing South?','12306','rail12306_transfers',
'G13|16:00 → 19:24|Nanjing South;G13|19:26 → 20:28|Hongqiao;G25|17:00 → 20:14|Nanjing South;G25|20:16 → 21:18|Hongqiao',
[['G13','01','Both segments are G13. The two minutes are a scheduled stop on the same service.'],['G25','23','Both legs show G25, a split itinerary on one service. Seat assignments can differ.']], 'rail train connection');
add('flight','Which airport?','Beijing → Shanghai · Jan 10, 2027','Find an early flight to Shanghai and compare arrival airports.','Ctrip · Wendao','ctrip_flights',
'China Eastern|PKX 07:20 → SHA 09:15|¥380;Air China|PEK 07:00 → SHA 09:15|¥500;China Eastern|PEK 07:00 → PVG 09:15|¥450',
[['All flights','012','The Daxing departure leaves 20 minutes later and still lands at 09:15. Displayed fares exclude any unlisted charges.'],['From Capital','12','Pudong is ¥50 less than Hongqiao from PEK at the same time. Prices are search quotes.']], 'plane fly airfare economy');
add('hotel','Two nights on the Bund','Shanghai · Jan 10–12, 2027','Which hotel stays under ¥1,400 for two adults sharing a room?','Ctrip · Wendao','ctrip_hotels',
'Metropolo|Nanjing Road · ¥539/night|¥1,078;Atour|Yuyuan metro · ¥693/night|¥1,386;Puyan|The Bund · ¥898/night|¥1,796',
[['Two nights','012','Metropolo and Atour fit the budget. Totals use twice the quoted nightly rate.'],['Under ¥1,400','01','Metropolo frees up ¥308 compared with Atour.']], 'lodging stay accommodation');
add('bags','Store a suitcase','Guangzhou South Station','Where can I leave a bag during a stopover at Guangzhou South?','Amap',find,
'Small luggage storage|Guangzhou South Station|West Plaza;Cunzhiji 存知己|138 Shizhou Middle Rd|Floor 1',
[['Both locations','01','The West Plaza listing puts you at the station. Look for 小件行李寄存处.'],['At the station','0','Use the West Plaza side of Guangzhou South.']], 'locker luggage bags layover');
add('access','Accessible restrooms','West Lake district · Hangzhou','Find accessible restrooms by landmark in the West Lake area.','Amap',find,
'Shuangfeng Village|Beside No. 1 双峰新村|Village;Lower Manjuelong|380 m west of Manjuelong × Shuangfeng|Road;Li Jilongshan|200 m northwest of West Trail × Longjing|Trail',
[['All landmarks','012','These map listings are labeled 无障碍洗手间, meaning accessible restrooms.'],['By the trail','2','The trail landmark is the junction with Longjing Road.']], 'accessibility wheelchair bathroom toilet');
add('ev','Charge an EV','Futian Port · Shenzhen','Where can I charge near the border crossing and switch to the metro?','Amap',find,
'Yintaiyuan|Futian Port Exit E|170 m;Shenrong Tower|1045 Fuqiang Rd|Garage;Jiafu Garden|Fuqiang × Guohua|80 m SW',
[['Three stations','012','Yintaiyuan is listed as a 170 m walk from Exit E.'],['Parking garage','1','The Shenrong Tower charger is in the basement parking garage.']], 'electric car charger driving');
add('baby','A nursing break','Suzhou Museum · Jiangsu','Is there a nursing room at Suzhou Museum? What name should I look for?','Amap',find,
'Suzhou Museum|225 Dongbei Street|Gusu;母乳哺育室|Nursing room|Chinese sign',
[['Museum address','01','The map lists a nursing room at the museum on Dongbei Street.'],['Chinese sign','1','Look for 母乳哺育室 inside 苏州博物馆.']], 'baby infant feeding mother family');
add('weather','Pack for two climates','Beijing → Dali · December 2026','Can I leave my winter coat behind when I go from Beijing to Dali?','Amap','maps_weather',
'Beijing|Low −6°C|High 0°C;Dali|Low 4°C|High 20°C;Beijing|Low −10°C|High −2°C;Dali|Low 3°C|High 18°C',
[['Dec 24','01','The daytime high is 20°C warmer in Dali, but the evening low is only 4°C. Pack layers.'],['Dec 26','23','Take the coat for Beijing. Dali’s sunny forecast still dips to 3°C.']], 'packing temperature forecast clothes');

// Each combined view follows a real result from one provider into another.
// Row references are local to the case. Original views remain available.
function combine(id,source,tools,label,question,rows,answer,notes={}){
  const c=cases.find(x=>x.id===id);
  const start=c.rows.length;
  const added=rows.split(';').map(r=>r.split('|'));
  c.source=source;
  c.tools=[...new Set([...c.tools,...tools.split(' ')])];
  c.notes=notes;
  c.question=question;
  c.rows.push(...added);
  c.views.unshift([label,added.map((_,i)=>start+i).join(''),answer]);
}
combine('buns','Meituan + RedNote + Amap','maps_text_search maps_search_detail maps_direction_walking','Compare',
'Go for the nearest deal or walk for reader-favorite shengjian?',
'Meituan · Yang’s|703 m from the metro|¥12;RedNote · Dong Tai Xiang|Readers liked the crispy base|东泰祥;Amap · Chongqing N. Rd|No. 188 · 2.33 km on foot|31 min',
'Choose Yang’s for a quick bite. The Dong Tai Xiang branch is a 31-minute walk from East Nanjing Road station.',
{maps_text_search:'Match the reader pick to Dong Tai Xiang on Chongqing North Road and find East Nanjing Road metro.'});
combine('dali','Meituan + Baidu Maps','baidu_search_places baidu_directions','Dinner plan',
'Bai dinner for two under ¥110. Can we walk from Dali’s South Gate?',
'Meituan · Gantong|¥51 per person · rated 4.8|¥102 for two;Baidu · Old Town branch|132 Hongwu Rd|洪武路132号;South Gate → dinner|2.20 km on foot|31 min',
'Leave the South Gate around 18:25 for a 19:00 dinner. The estimate leaves ¥8 in your budget.',
{baidu_search_places:'Match Gantong at 132 Hongwu Road to the Meituan listing and locate the Old Town South Gate.'});
combine('halal','Amap + Baidu Maps','baidu_search_places baidu_directions','Two options',
'Find halal paomo near Bell Tower metro in Xi’an.',
'Amap · Lao Jin Jia|216 Beiyuanmen|470 m;Baidu · Lao Sun Jia|21 Beiyuanmen|639 m;Exit A → Lao Sun Jia|Walking route on Baidu|9 min',
'Both names include 清真. The street numbers distinguish the two shops. Amap lists Lao Jin Jia closer to Exit A.',
{baidu_search_places:'Find a second paomo shop on Beiyuanmen and the Bell Tower station exit.'});
combine('veg','Meituan + Amap',find,'Match the door',
'Two vegetarian restaurants share a Chengdu address. Which door for the higher rating?',
'Green Island · 4.6|3 Jinma Street|Unit 208;Yi Ye Yi Shi Jie · 4.8|3 Jinma Street|Unit 212;Amap · Wenshufang|一叶一世界·健康蔬食|金马街3号附212号',
'Head to unit 212. Meituan puts the difference at ¥13 per person.',
{maps_text_search:'Match the higher-rated restaurant by name and unit number in Amap.'});
combine('reviews','RedNote + Amap + Meituan','maps_text_search restaurant_research','Find the shop',
'Which restaurant gets praise for its crust, and where is a Shanghai branch?',
'RedNote · Reader pick|Dong Tai Xiang · 东泰祥|Crisp base;Amap · Dagu Rd corner|Chongqing North Road|No. 188;Meituan · Same address|People’s Square metro|≈ 400 m',
'Take metro line 1, 2 or 8 to People’s Square for the Chongqing North Road branch.');
combine('family','Ctrip + Amap','maps_weather','Rain plan',
'With light rain in Yangshuo, which short family trip includes crafts?',
'Amap · Dec 23|Light rain|9°C;Ctrip · Yulong River|Bamboo raft · 1–3h|From ¥150;Ctrip · Shiwai Taoyuan|Lake boat and crafts · 1–2h|From ¥50',
'Shiwai Taoyuan adds papermaking to the boat ride and starts ¥100 lower per person.');
combine('bund','Ctrip + Amap','ctrip_hotels maps_text_search maps_search_detail maps_direction_walking','Hotel walk',
'What free historic stop can I reach from the Metropolo in about 15 minutes?',
'Ctrip · Signal Tower|Historic weather station|Free entry;Amap · Metropolo|98 East Nanjing Rd|Start;Hotel → Signal Tower|924 m along the Bund|12 min',
'Walk east along Nanjing Road, then south on Zhongshan East 1st Road to the tower.');
combine('surf','Amap + Meituan','meituan_attractions','Lesson prices',
'Where can we meet in Houhai and what does a beginner surf lesson cost?',
'Amap · Houhai Surf Base|Yacht Pier|No. 1;Meituan · Group of four|One coach|¥160 pp;Meituan · Private|One coach|¥360 pp',
'Meet at the pier. The area’s small-group rate is ¥200 less per person than a private lesson.',
{meituan_attractions:'Compare beginner lesson prices across Houhai village, independent of the meeting point.'});
combine('train','12306 + Amap','rail12306_stops maps_text_search maps_search_detail maps_direction_transit_integrated','Train + metro',
'Can I reach East Nanjing Road by 15:45 after taking G11 from Beijing?',
'12306 · G11|Beijing South → Hongqiao|10:03–14:39;Station buffer|Allow 15 minutes|14:54;Amap · Metro Line 10|39m 28s to East Nanjing Rd|≈ 15:34',
'Yes. G11 was ¥661 in second class. With a 15-minute transfer allowance, that leaves about 11 minutes.',
{maps_text_search:'Locate the G11 arrival station and East Nanjing Road metro in Shanghai.'});
combine('hotel','Ctrip + Amap','maps_text_search','Nearest exit',
'Which Bund hotel fits ¥1,400 for two nights and has a short metro walk?',
'Ctrip · Metropolo|¥539 × 2 nights|¥1,078;Amap · Matched branch|98 East Nanjing Road|南京东路98号;East Nanjing Rd metro|Exit 7|400 m',
'Use exit 7 for the hotel at No. 98. The two-night room estimate leaves ¥322.');
combine('bags','Amap + Baidu Maps','baidu_search_places','Station clues',
'Which side and floor should I look for to store a bag at Guangzhou South?',
'Amap · Small luggage|Station side|West Plaza;Baidu · Small luggage|Station level|F1;Sign to look for|小件行李寄存处|Left luggage',
'Amap points to the West Plaza. Baidu lists a first-floor luggage counter on Nanzhan North Road.');

add('stay','Art Deco hotel + dinner','The Bund · Shanghai','Find an Art Deco hotel under ¥600 a night and a local dinner we can walk to.','Ctrip + Meituan + Amap','ctrip_hotels meituan_restaurants maps_text_search maps_search_detail maps_direction_walking',
'Metropolo · The Bund|98 East Nanjing Road|¥539/night;Zhengding · 本帮菜|Shanghainese food · ¥72 each|≈ ¥144 for two;Walk from the hotel|137 m to 324 Middle Sichuan Road|2 min;Metropolo|Art Deco · former bank|¥539/night;Jewel · 沙美大楼|1918 bank building|¥503/night;Ji Hotel · Ningbo Rd|Historic building · modern rooms|¥468/night;One room for two|10–12 Jan 2027 · 2 × ¥539|¥1,078;One dinner for two|上海正顶菜馆 · 2 × ¥72|≈ ¥144',
[['Stay + dinner','012','Stay at the Metropolo in a converted 1920s bank. Walk two minutes to Zhengding for Shanghainese cooking.'],['Hotel styles','345','All three fit the nightly budget. The Metropolo is the Art Deco pick, with East Nanjing Road metro exit 7 about 400 m away.'],['Trip cost','67','Allow about ¥1,222 for two nights and one dinner for two.']],
'hotels dinner near hotel heritage historic architecture nearby restaurants shanghai 上海 外滩 锦江都城');
cases.at(-1).notes={
  ctrip_hotels:'Compare historic hotels near the Bund for two adults on 10–12 January 2027.',
  meituan_restaurants:'Find Shanghainese restaurants and their average spend per person.',
  maps_search_detail:'Match the hotel at 南京东路98号 and the restaurant at 四川中路324号.',
  maps_direction_walking:'Route between those two map pins. Amap returned 137 m in 110 seconds.'
};

const sections=[
  ['buns','dali','halal','veg','reviews'],
  ['stay','hotel','bund'],
  ['gulou','erhai','family','surf'],
  ['train','upgrade','split','flight'],
  ['bags','access','ev','baby','weather']
];
const order=sections.flat();
cases.sort((a,b)=>order.indexOf(a.id)-order.indexOf(b.id));
