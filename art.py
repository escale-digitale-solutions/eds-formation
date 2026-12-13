# Vignettes vectorielles EDS. Les détails de chaque scène sont animés en CSS.
def glyph(scene):
 data={
 "pin":'<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.65"/>',
 "time":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "people":'<path d="M3 19v-1a5 5 0 0 1 5-5h3a5 5 0 0 1 5 5v1M16 5a3 3 0 0 1 0 6M18 14a5 5 0 0 1 3 4v1"/><circle cx="9.5" cy="7.5" r="3.5"/>',
 "message":'<path d="M6 4h12a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3h-8l-6 3.2V17a3 3 0 0 1-1-2V7a3 3 0 0 1 3-3Z"/><path d="M8 9h8M8 13h5"/>',
 "cal":'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4m10-4v4M3 10h18m-13 5 2 2 5-4"/>',
 "book":'<path d="M12 6C8.5 4 6 4 2 5v14c4-1.6 7-1 10 1 3-2 6-2.6 10-1V5c-4-1-6.5-1-10 1v14Z"/>',
 "auto":'<rect x="2" y="3" width="7" height="7" rx="2"/><rect x="15" y="14" width="7" height="7" rx="2"/><path d="M5.5 10v4a4 4 0 0 0 4 4H15m3.5-4v-4a4 4 0 0 0-4-4H9"/>',
 "check":'<path d="m5 12 4 4 10-10"/>',
 "arrow":'<path d="M4.5 12h15m-6-6 6 6-6 6"/>',
 "out":'<path d="M5 19 18.5 5.5M7 5.5h11.5V17"/>',
 "up":'<path d="M12 20V4m-6 6 6-6 6 6"/>',
 "bars":'<path d="M4 6h16M4 12h16M4 18h16"/>',
 "cross":'<path d="M5 5l14 14M5 19 19 5"/>',
 "news":'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h5m-5 3h8"/>'
 }
 return '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+data[scene]+'</svg>'

def objectart(i):
 scene=[
 '''<g transform="translate(52 25) rotate(-12 56 60)">
 <rect x="-2" y="5" width="108" height="126" rx="13" fill="#699883"/>
 <rect width="108" height="126" rx="13" fill="url(#paper)"/><circle cx="25" cy="27" r="10" fill="#91b9a2"/><path d="M46 23h39M46 33h23M19 54h69M19 67h49M19 80h64M19 94h32" stroke="#90aa9b" stroke-width="5" stroke-linecap="round"/>
 </g><g class="lift"><g transform="translate(109 58) rotate(9 50 50)"><path d="M47 0C60 10 76 16 94 18v27Q94 85 47 108Q0 85 0 45V18C20 16 34 10 47 0" fill="#2f604f" stroke="#244b40" stroke-width="3"/><path d="M47 -4C60 6 76 12 94 14v27Q94 81 47 104Q0 81 0 41V14C20 12 34 6 47 -4" fill="url(#coat)" stroke="#d4eadb" stroke-width="2"/><path d="M47 3v94Q6 76 6 42V20Q30 16 47 3" fill="#fff" opacity=".17"/><path d="m28 48 13 13 25-28" stroke="white" fill="none" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g></g>''',
 '''<g transform="translate(81 21) rotate(9 56 60)"><rect x="1" y="5" width="110" height="128" rx="12" fill="#dab677"/><rect width="110" height="128" rx="12" fill="url(#paper)"/><path d="M22 24h38" stroke="#226265" stroke-width="7" stroke-linecap="round"/><path d="M22 45h63M22 58h52M22 71h65" stroke="#cccdc3" stroke-width="5" stroke-linecap="round"/>
 <path d="m70 101 7 6 14-16" stroke="#5a856c" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
 <g class="lift"><g transform="rotate(-13 85 101)"><rect x="36" y="66" width="99" height="86" rx="20" fill="#be7913"/><rect x="36" y="61" width="99" height="86" rx="20" fill="url(#coat)" stroke="#fff1bc" stroke-width="2"/><path d="M68 90v19q0 10 10 10h18m6-4V98q0-9-10-9H74" fill="none" stroke="#173c39" stroke-width="4"/><g stroke="#173c39" stroke-width="4" fill="white"><rect x="57" y="80" width="20" height="20" rx="5"/><rect x="92" y="108" width="20" height="20" rx="5"/></g></g></g>''',
 '''<g transform="rotate(-12 110 86)"><rect x="43" y="28" width="140" height="110" rx="14" fill="#ae7281"/><rect x="44" y="23" width="140" height="110" rx="14" fill="url(#paper)"/><rect x="53" y="32" width="122" height="92" rx="10" fill="url(#coat)"/><circle cx="138" cy="58" r="15" fill="#fff2ca"/><path d="M53 95Q93 53 131 93L175 105v10q0 9-10 9H63q-10 0-10-10" fill="#a95472"/><path d="M53 105q31 17 70-12t52-15v36q0 10-10 10H63q-10 0-10-10" fill="#522a51"/></g>
 <g class="lift"><g transform="rotate(10 166 112)"><circle cx="166" cy="117" r="40" fill="#bc556e"/><circle cx="166" cy="113" r="40" fill="url(#coat)" stroke="#ffedea" stroke-width="2"/><path d="M155 97q0-5 5-2l24 15q5 3 0 6l-24 15q-5 3-5-3" fill="white"/></g></g>
 <g transform="translate(38 122) rotate(-6)"><rect width="90" height="38" rx="12" fill="#fff"/><path d="M15 17v4m9-10v16m9-12v8m9-17v26m9-22v18m9-13v8m9-13v18m9-12v6" stroke="#b85176" stroke-width="4" stroke-linecap="round"/></g>''',
 '''<g transform="rotate(8 127 85)"><rect x="64" y="28" width="145" height="111" rx="12" fill="#6699a3"/><rect x="64" y="23" width="145" height="111" rx="12" fill="url(#paper)"/><path d="M64 45h145" stroke="#b5cfce"/><circle cx="79" cy="35" r="3" fill="#69a798"/><circle cx="90" cy="35" r="3" fill="#e0ab53"/><circle cx="101" cy="35" r="3" fill="#cf7d9d"/><rect x="122" y="57" width="72" height="36" rx="6" fill="#b9ddcd"/><path d="M130 106h59m-59 10h36" stroke="#8eb0b6" stroke-width="5" stroke-linecap="round"/></g>
 <g class="lift"><g transform="rotate(-10 80 114)"><rect x="30" y="70" width="109" height="85" rx="16" fill="#0c202a"/><rect x="30" y="65" width="109" height="85" rx="16" fill="url(#coat)" stroke="#98c5bb" stroke-width="1.5"/><path d="m63 94-13 13 13 13m42-26 13 13-13 13" fill="none" stroke="#e6faf4" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="m92 88-15 38" stroke="#ffbd51" stroke-width="6" stroke-linecap="round"/></g></g>'''
 ][i]
 hi,lo=[('#96c9a1','#246651'),('#ffe78b','#fca519'),('#ffb7bb','#e86b87'),('#588c8a','#123243')][i]
 return f'''<svg viewBox="0 0 240 186" class="cat-art" aria-hidden="true"><defs><linearGradient id="coat{i}" x1=".2" y1="0" x2=".8" y2="1"><stop stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient><linearGradient id="paper{i}" x2=".4" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="#f6faf8"/></linearGradient></defs><g class="object-s">{scene.replace('#paper)',f'#paper{i})').replace('#coat)',f'#coat{i})')}</g></svg>'''

def under(text):
 return f'''<span class="ink-swipe">{text}<svg aria-hidden="true" viewBox="0 0 332 19" fill="none" preserveAspectRatio="none"><path pathLength="1" d="M2 14C74 3 265-2 329 10" stroke="#ffb52e" stroke-width="6" stroke-linecap="round"/></svg></span>'''
