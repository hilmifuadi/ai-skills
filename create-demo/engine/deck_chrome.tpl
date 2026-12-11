<div class="cam hidden" id="cam" style="--sz:220px">
  <div class="ring"></div>
  <div class="face" id="face">
    <video id="vid" autoplay playsinline muted></video>
    <div class="ph"><svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#EDE6DA"/><circle cx="100" cy="86" r="36" fill="#D9C8B4"/><path d="M30 210c6-54 38-78 70-78s64 24 70 78z" fill="#C9B49C"/></svg>
      <button class="go2" id="camgo" type="button">{{t:cam_on}}</button></div>
  </div>
  <button class="x" id="camx" type="button" aria-label="{{t:cam_hide}}" title="{{t:cam_hide}} (C)">&times;</button>
  <div class="grip" id="grip" role="slider" tabindex="0" aria-label="{{t:cam_size}}" aria-valuemin="120" aria-valuemax="460" aria-valuenow="220"></div>
</div>
<div class="ov" id="ovcam" role="dialog" aria-modal="true" aria-labelledby="chh"><div class="ch">
  <h2 id="chh">{{t:ch_title}} <span class="chb">Chrome</span></h2>
  <p>{{t:ch_intro}}</p>
  <ol>
    <li><div>{{t:ch_1}}<div class="cp"><input id="chflag" readonly aria-label="flags"><button type="button" data-cp="chflag">{{t:copy}}</button></div></div></li>
    <li><div>{{t:ch_2}}</div></li>
    <li><div>{{t:ch_3}}<div class="cp"><input id="chorg" readonly aria-label="origin"><button type="button" data-cp="chorg">{{t:copy}}</button></div></div></li>
    <li><div>{{t:ch_4}}</div></li>
  </ol>
  <div class="end2"><span>{{t:ch_end}}</span><button type="button" id="chx">{{t:close}}</button></div>
</div></div>
<div id="msg" role="status"><div id="msgt"></div><button type="button" id="msgx">{{t:ok}}</button></div>
<div id="laser"></div>
<div id="zt" aria-live="polite"></div>
<canvas id="ink" aria-hidden="true"></canvas><canvas id="inklive" aria-hidden="true"></canvas>
<div id="pen" role="toolbar" aria-label="{{t:pen_bar}}" aria-orientation="vertical">
  <button class="sw" type="button" data-c="0" style="--c:#E5483A" aria-label="{{t:red}}" title="{{t:red}} (1)"></button>
  <button class="sw" type="button" data-c="1" style="--c:#151821" aria-label="{{t:ink}}" title="{{t:ink}} (2)"></button>
  <button class="sw" type="button" data-c="2" style="--c:var(--acc)" aria-label="{{t:teal}}" title="{{t:teal}} (3)"></button>
  <button class="sw" type="button" data-c="3" style="--c:#F2A900" aria-label="{{t:yellow}}" title="{{t:yellow}} (4)"></button>
  <button class="ic" id="phi" type="button" aria-pressed="false" aria-label="{{t:hilite}}" title="{{t:hilite}} (H)"><svg viewBox="0 0 24 24"><path d="M8.5 13.5l6.5-6.5 3 3-6.5 6.5zM8.5 13.5L7 18l4.5-1.5M4 21h9"/></svg></button>
  <hr>
  <button class="ic" id="pundo" type="button" aria-label="{{t:undo}}" title="{{t:undo}} (Z)"><svg viewBox="0 0 24 24"><path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/></svg></button>
  <button class="ic" id="pclear" type="button" aria-label="{{t:clear}}" title="{{t:clear}} (X)"><svg viewBox="0 0 24 24"><path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/></svg></button>
  <button class="ic done" id="poff" type="button" aria-label="{{t:pen_done}}" title="{{t:pen_done}} (P)"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg></button>
</div>
<div id="demo" aria-label="{{t:demo}}">
  <iframe id="dframe" title="{{t:demo}}"></iframe>
  <div id="dlaunch">
    <h2>{{t:demo_title}}</h2>
    <p>{{t:demo_intro}}</p>
    <div class="urlrow"><label for="dbase">{{t:demo_url}}</label><input id="dbase" type="url" spellcheck="false" placeholder="http://localhost:3000"><button type="button" id="dbaseok">{{t:demo_set}}</button></div>
    <div class="three">
      <button class="big" id="dface" type="button" aria-pressed="false"><b>1</b><span>{{t:demo_1}}</span><small>{{t:demo_1s}}</small></button>
      <a class="big" id="dopen" target="hkdemo" rel="noopener"><b>2</b><span>{{t:demo_2}}</span><small id="durl2">{{t:demo_2s}}</small></a>
      <button class="big" id="dtry" type="button"><b>3</b><span>{{t:demo_3}}</span><small>{{t:demo_3s}}</small></button>
    </div>
    <p class="fine">{{t:demo_back}}</p>
  </div>
</div>
<div id="dstrip">
  <span class="tag"><i></i>{{t:demo_tag}}</span>
  <input id="durl" type="text" spellcheck="false" autocomplete="off" aria-label="{{t:demo_url}}">
  <button id="dreload" type="button" title="{{t:reload}}"><svg viewBox="0 0 24 24"><path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/></svg>{{t:reload}}</button>
  <a id="dnew" target="hkdemo" rel="noopener" title="{{t:newtab}}"><svg viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5H5V6h5"/></svg>{{t:newtab}}</a>
  <button id="dpip" type="button" aria-pressed="false" title="{{t:floatcam}}"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18.5c1.4-2.2 3.3-3.2 5.5-3.2s4.1 1 5.5 3.2"/></svg>{{t:floatcam}}</button>
  <span class="blank">{{t:demo_blank}}</span>
  <span class="sp"></span>
  <button id="dpen" type="button" aria-pressed="false" title="{{t:pen}} (P)"><svg viewBox="0 0 24 24"><path d="M4 20l1.5-5L16 4.5 19.5 8 9 18.5zM14 6.5l3.5 3.5"/></svg>{{t:pen}}</button>
  <button id="dback" class="pri" type="button" title="{{t:back}} (D)"><svg viewBox="0 0 24 24"><path d="M15 18l-6-6 6-6"/></svg>{{t:back}}</button>
</div>
<nav id="bar" aria-label="controls">
  <a id="bhome" href="./" title="{{t:home}}" aria-label="{{t:home}}" hidden><svg viewBox="0 0 24 24"><path d="M3 11l9-7 9 7M5 10v10h5v-6h4v6h5V10"/></svg></a>
  <span class="sep" id="bhomesep" hidden></span>
  <button id="bprev" type="button" aria-label="{{t:prev}}" title="{{t:prev}} (&larr;)"><svg viewBox="0 0 24 24"><path d="M15 18l-6-6 6-6"/></svg></button>
  <span id="count">1 / 1</span>
  <button id="bnext" type="button" aria-label="{{t:next}}" title="{{t:next}} (&rarr;)"><svg viewBox="0 0 24 24"><path d="M9 18l6-6-6-6"/></svg></button>
  <button id="bgrid" type="button" aria-label="{{t:all}}" aria-pressed="false" title="{{t:all}} (O)"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg></button>
  <span class="sep"></span>
  <button id="bnotes" type="button" aria-label="{{t:notes}}" aria-pressed="false" title="{{t:notes}} (N)"><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5zM9 9h6M9 13h6M9 17h3"/></svg></button>
  <button id="bcam" type="button" aria-label="{{t:camera}}" aria-pressed="false" title="{{t:camera}} (C)"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18.5c1.4-2.2 3.3-3.2 5.5-3.2s4.1 1 5.5 3.2"/></svg></button>
  <button id="bpen" type="button" aria-label="{{t:pen_t}}" aria-pressed="false" title="{{t:pen_t}} (P)"><svg viewBox="0 0 24 24"><path d="M4 20l1.5-5L16 4.5 19.5 8 9 18.5zM14 6.5l3.5 3.5"/></svg></button>
  <button id="bdemo" type="button" aria-label="{{t:demo}}" aria-pressed="false" title="{{t:demo}} (D)"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M10.5 8l3.5 2-3.5 2z"/></svg></button>
  <button id="blaser" type="button" aria-label="{{t:laser}}" aria-pressed="false" title="{{t:laser}} (L)"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg></button>
  <button id="bfs" type="button" aria-label="{{t:fullscreen}}" title="{{t:fullscreen}} (F)"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>
  <button id="bhelp" type="button" aria-label="{{t:help}}" title="{{t:help}} (?)"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 0 1 4.8 1c0 1.7-2.3 2-2.3 3.5M12 17h.01"/></svg></button>
</nav>
<div class="ov" id="ovgrid" aria-label="{{t:all}}"><h2>{{t:all}}</h2><div id="grid"></div></div>
<div class="ov" id="ovhelp" aria-label="{{t:help}}"><h2>{{t:help}}</h2><div class="keys">
  <kbd>&rarr; Space PageDown</kbd><span>{{t:k_next}}</span><kbd>&larr; PageUp</kbd><span>{{t:k_prev}}</span><kbd>Home End</kbd><span>{{t:k_ends}}</span>
  <kbd>O</kbd><span>{{t:k_all}}</span><kbd>N</kbd><span>{{t:k_notes}}</span>
  <kbd class="kd">D</kbd><span class="kd">{{t:k_demo}}</span>
  <kbd>P</kbd><span>{{t:k_pen}}</span><kbd>1 2 3 4 &middot; H</kbd><span>{{t:k_cols}}</span><kbd>Z &middot; X</kbd><span>{{t:k_undo}}</span>
  <kbd>C</kbd><span>{{t:k_cam}}</span><kbd>[ ]</kbd><span>{{t:k_camsz}}</span>
  <kbd>Ctrl + scroll &middot; Ctrl 0</kbd><span>{{t:k_zoom}}</span><kbd>L</kbd><span>{{t:k_laser}}</span><kbd>F</kbd><span>{{t:k_fs}}</span><kbd>Ctrl P</kbd><span>{{t:k_print}}</span><kbd>Esc</kbd><span>{{t:k_esc}}</span>
</div><p class="hint">{{t:help_hint}}</p></div>
<aside id="notes" aria-label="{{t:notes}}"><h4>{{t:notes}}</h4><div id="nside"><button id="timer" type="button" title="{{t:timer_hint}}">00:00</button><div>{{t:next_up}}: <b id="nnext"></b></div></div><div id="ntext" data-empty="{{t:no_notes}}"></div></aside>
