/* @ds-bundle: {"format":4,"namespace":"FairHealth","components":[{"name":"Tag"},{"name":"MarcaTexto"},{"name":"FilaDePessoas"},{"name":"PictogramaDegrade"},{"name":"GradeDePontos"},{"name":"Venn"},{"name":"CartaoDeDado"}]} */
(function(){
var h=React.createElement;
function Tag(p){var v=p.variant||'tiffany';return h('span',{className:'fh-tag fh-tag--'+v},p.children);}
function MarcaTexto(p){var f=p.forma==='pilula'?' fh-mk--pilula':'';return h('span',{className:'fh-mk'+f},p.children);}
var PESSOA='M4 150V84a32 32 0 0 1 64 0v66z';
function FilaDePessoas(p){var n=p.total||10,f=p.preenchidas==null?8:p.preenchidas,k=[];
 for(var i=0;i<n;i++){k.push(h('g',{key:i,transform:'translate('+(i*90)+' 0)',fill:i<f?'var(--tiffany)':'var(--menta-clara)'},h('circle',{cx:36,cy:22,r:20}),h('path',{d:PESSOA})));}
 return h('svg',{viewBox:'0 0 '+(n*90-18)+' 160',width:p.largura||(n*45),role:'img','aria-label':f+' de '+n},k);}
var CORPO='M0 238A45 45 0 0 1 45 193H315A45 45 0 0 1 360 238V540A33 33 0 0 1 294 540V324A6 6 0 0 0 282 324V940A48 48 0 0 1 186 940V554A6 6 0 0 0 174 554V940A48 48 0 0 1 78 940V324A6 6 0 0 0 66 324V540A33 33 0 0 1 0 540Z';
function PictogramaDegrade(p){var cores=['var(--menta-clara)','var(--menta)','var(--lente)','var(--verde-profundo)'],k=cores.map(function(c,i){return h('g',{key:i,transform:'translate('+(i*120)+' 0)',fill:c},h('circle',{cx:180,cy:80,r:80}),h('path',{d:CORPO}));});
 return h('svg',{viewBox:'0 0 720 1000',width:p.largura||144,role:'img','aria-label':'Pessoas'},k);}
function GradeDePontos(p){var n=p.total||100,f=p.preenchidos==null?44:p.preenchidos,q=p.forma==='quadrado',k=[];
 for(var i=0;i<n;i++){var x=(i%10)*(q?64:36),y=Math.floor(i/10)*(q?64:36),on=i<f;
  k.push(q?h('rect',{key:i,x:x,y:y,width:52,height:52,rx:12,fill:on?'var(--tiffany)':'none',stroke:on?'none':'var(--verde-tinta)',strokeWidth:2}):h('circle',{key:i,cx:x+14,cy:y+14,r:14,fill:on?'var(--tiffany)':'var(--menta-clara)'}));}
 var s=q?640:360;return h('svg',{viewBox:'-3 -3 '+(s+6)+' '+(s+6),width:p.largura||240,role:'img','aria-label':f+' de '+n},k);}
function linhas(t){if(!t||t.length<14)return [t];var m=Math.floor(t.length/2),i=t.lastIndexOf(' ',m),j=t.indexOf(' ',m);var k=(i<0||(j>=0&&j-m<m-i))?j:i;return k<0?[t]:[t.slice(0,k),t.slice(k+1)];}
function Venn(p){var esc=p.tom==='escuro',cc=esc?'#fff':'var(--tiffany)',op=esc?.14:.5,lente=esc?'var(--tiffany)':'var(--lente)',lo=esc?1:.6,tx=esc?'#fff':'var(--verde-tinta)',fs=esc?26:30,ls=esc?0:3;
 function tt(t,x,y,size,wt,fill,sp){var L=linhas(t);return h('text',{x:x,y:y-(L.length-1)*size*.6,textAnchor:'middle',fontSize:size,fontWeight:wt,letterSpacing:sp,fill:fill,fontFamily:'var(--font-sans)'},L.map(function(l,i){return h('tspan',{key:i,x:x,dy:i?size*1.2:0},l);}));}
 return h('svg',{viewBox:'0 0 500 520',width:p.largura||320,role:'img'},
  h('circle',{cx:250,cy:170,r:150,fill:cc,fillOpacity:op}),h('circle',{cx:250,cy:350,r:150,fill:cc,fillOpacity:op}),
  h('path',{d:'M130 260A150 150 0 0 1 370 260A150 150 0 0 1 130 260Z',fill:lente,fillOpacity:lo}),
  tt(p.cima,250,esc?120:130,fs,500,tx,ls),tt(p.baixo,250,esc?410:405,fs,500,tx,ls),tt(p.centro,250,268,esc?20:24,800,'var(--verde-tinta)',0));}
function CartaoDeDado(p){var t=p.tom||'branco';return h('div',{className:'fh-card fh-card--'+t},
 p.titulo&&h('div',{className:'fh-card__t'},p.titulo),
 h('div',{className:'fh-card__n'},p.numero,h('span',{className:'fh-card__u'},p.unidade||'%')),
 h('div',{className:'fh-card__d'},p.children),
 p.fonte&&h('div',{className:'fh-card__f'},'Fonte: '+p.fonte));}
window.FairHealth={Tag:Tag,MarcaTexto:MarcaTexto,FilaDePessoas:FilaDePessoas,PictogramaDegrade:PictogramaDegrade,GradeDePontos:GradeDePontos,Venn:Venn,CartaoDeDado:CartaoDeDado};
})();
