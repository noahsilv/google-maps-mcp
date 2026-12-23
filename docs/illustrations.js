// Small travel illustrations, rendered locally from fixed SVG paths.
const illustrations = (()=>{
const ink='#092533',sky='#103343',mint='#82e9c0',cream='#fff1ca',sand='#ffb568',sea='#277380',coral='#ef8060';
const path=(d,f=ink,s='none',w=3)=>'<path d="'+d+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'"/>', line=(d,s=mint,w=4)=>path(d,'none',s,w);
const circle=(cx,cy,r,f=ink)=>'<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="'+f+'"/>',box=(x,y,w,h,r,f=ink)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+f+'"/>';
const bun=(x,y)=>'<g transform="translate('+x+' '+y+')">'+path('M-29 10Q-36-8-8-21L0-28 8-21Q36-8 29 10Q0 23-29 10',cream)+line('M-4-19Q-14-12-16 2M1-18L2-4M8-17Q20-9 20 2',sand,3)+'</g>';
const steam=line('M138 55c10-15-11-14 0-30M160 50c10-15-11-14 0-30',cream,3);
const house=box(104,82,112,65,2,cream)+path('M77 88Q125 80 142 56H178Q193 80 243 88L229 95H89Z')+box(146,105,29,42,3,ink)+box(114,103,19,22,1,sea)+box(188,103,19,22,1,sea);
const wheel=(x)=>circle(x,113,31,cream)+circle(x,113,26,ink);
const mountain=path('M0 142L73 54 105 83 165 17 216 79 241 50 325 138V165H0Z','#295765')+path('M111 77L165 17 213 76 171 48 154 59 152 48Z','#83bdb9');
const sun=circle(222,68,49,sand);
const stars=path('M69 32l3 9 9 3-9 3-3 9-3-9-9-3 9-3ZM274 82l2 6 6 2-6 2-2 6-2-6-6-2 6-2Z',cream);
const train=path('M28 98H202Q232 98 285 138L289 144H28Z',cream)+line('M30 136H265',sea,5)+path('M214 106H229L255 125H220Z')+Array.from({length:9},(_,i)=>box(35+i*19,108,14,11,3)).join('');
const bowl=path('M81 87H238Q226 151 161 150Q99 149 81 87',cream)+line('M92 103H227M113 127H207',coral,5);
const fig={
stay:box(46,78,121,78,2,sand)+box(68,48,77,105,1,cream)+box(88,31,37,122,2,sand)+line('M106 31V12',cream,3)+[58,77,97,115,134,151].map((x,i)=>[0,1,2].map(j=>box(x,(i===0||i===5?89:i===1||i===4?58:42)+j*19,7,12,1,ink)).join('')).join('')+box(85,111,43,44,2,ink)+box(95,122,23,32,1,mint)+box(77,105,59,8,2,coral)+circle(229,84,8,sand)+path('M177 134A52 48 0 0 1 281 134Z',cream)+line('M193 122Q198 104 216 101',sand,5)+box(166,136,126,8,4,mint)+box(209,144,40,9,2,sea),

buns:steam+bun(159,81)+bun(119,102)+bun(201,102)+box(72,110,176,37,8,sand)+line('M76 120H245M76 136H245',ink,3)+line('M195 78L275 28M199 87L286 50',cream,5),
dali:mountain+house+line('M61 144L63 101M264 147V96',ink,6)+circle(62,100,19,mint)+circle(264,96,22,mint),
halal:circle(144,59,39,cream)+circle(157,46,34,sky)+bowl+line('M159 84q-4-24 19-29l74-19M171 85q0-20 20-23l65-17',sand,4),
veg:path('M160 137Q72 132 69 48Q159 48 160 137',mint)+path('M160 137Q146 34 248 26Q251 121 160 137',cream)+line('M109 82L160 132L211 66M160 132V148M190 92H220M190 92V64',sea,5),
reviews:box(62,31,152,75,20,cream)+path('M84 103V127L110 103',cream)+line('M86 53H178M86 69H144',sea,6)+box(146,79,119,58,16,mint)+path('M226 130L248 151V130',mint)+path('M207 124L189 105Q186 86 207 98Q229 85 225 105Z',coral),
gulou:stars+line('M107 39H213L160 94V143M129 143H191',cream,6)+path('M125 55H195L160 88Z',coral)+line('M169 70L217 17',mint,4)+circle(186,51,10,coral)+circle(202,35,9,coral),
erhai:mountain+wheel(94)+wheel(226)+line('M94 113L126 66H194L153 113H94M153 113L117 48M109 48H130M226 113L192 45H213',mint,5),
family:mountain+path('M41 115Q165 132 282 111L255 143H70Z',sand)+line('M97 117V83Q153 42 210 83V117',ink,7)+path('M84 85Q154 27 223 85Z',cream)+line('M246 87L191 155',mint,6),
bund:box(119,66,92,81,3,cream)+path('M109 74H221L166 22Z')+circle(165,62,17,cream)+line('M165 50V62L174 67',ink,3)+[132,159,186].map(x=>box(x,94,13,55,5)).join('')+line('M164 25V7',mint),
surf:path('M15 150Q154-18 259 78Q169 46 190 148Z',mint)+path('M27 150Q137 39 214 64Q136 63 170 150Z',sea)+path('M220 144Q167 72 264 18Q279 101 220 144',cream)+line('M220 141L262 26',coral,5),
train:mountain+train,
upgrade:box(96,31,102,78,21,mint)+box(116,37,63,23,7,cream)+box(97,106,136,26,12,cream)+line('M121 131V148M204 131V148M98 90H128M193 90H222',ink,9)+circle(241,64,24,ink)+path('M241 45L259 64H248V80H234V64H223Z',sand),
split:line('M94 150V111Q94 76 153 76H194Q229 76 229 37M94 76V37',cream,9)+circle(94,37,15,coral)+circle(229,37,15,mint)+circle(94,140,14,mint),
flight:path('M39 103L64 91 132 94 78 47 102 40 179 74 249 44Q287 38 276 57L199 96 164 144 137 147 149 110 81 123Z',cream)+line('M41 140L93 133M32 126L52 122',mint,3),
hotel:house+box(47,104,229,38,6,ink)+box(52,109,98,22,5,cream)+box(156,109,114,22,5,cream)+box(44,123,235,24,5,mint)+line('M52 143V153M270 143V153',ink,6),
bags:line('M136 69V20H188V69',cream,8)+box(94,55,136,85,12,sand)+line('M119 55V140M201 55V140',ink,8)+circle(120,146,7)+circle(203,146,7)+box(134,81,45,25,5,mint),
access:circle(144,32,14,cream)+line('M145 55L150 91H193L212 131H228M150 69H182',cream,11)+line('M124 78A35 35 0 1 0 172 114',mint,9),
ev:box(88,24,96,124,12,mint)+box(99,37,73,70,6,ink)+path('M142 43L115 77H133L126 100 155 63H138Z',sand)+line('M185 114Q231 156 231 91V73M217 52V35M239 52V35',cream,6)+box(209,48,39,32,9,cream),
baby:circle(154,88,59,cream)+circle(132,86,5)+circle(176,86,5)+line('M140 106Q155 121 169 106M152 29Q175 54 148 56Q132 54 143 42',ink,5)+circle(114,101,7,coral)+circle(193,101,7,coral),
weather:circle(183,71,45,sand)+circle(101,102,25,cream)+circle(142,88,39,cream)+circle(181,104,24,cream)+box(97,97,84,31,1,cream)+line('M104 136L99 146M136 136L131 146M168 136L163 146',mint,6)
};
const water=box(0,153,325,30,0,'#155261')+line('M50 164h47m20 9h54m25-8h39m18 8h30','#529297',2);
return Object.fromEntries(Object.entries(fig).map(([k,v],i)=>[k,(k==='weather'?stars:sun)+path('M0 155Q83 81 167 131T325 96V155Z','#194855')+v+water]))
})();
