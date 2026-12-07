const pptxgen = require('pptxgenjs');
const P = { dark:'2B1D16', red:'C0392B', yel:'F4B942', grn:'2E7D4F', pink:'D94E8F', cream:'FFF6E9', white:'FFFFFF' };
const H='Cambria', B='Calibri', S=7.5;
const NAME='Taquería El Sabor', HANDLE='@tutaqueria';

// [tipo, fondo, titulo, subtitulo, extra]
const posts = [
 ['big','dark','¡Abrimos hoy!','Ven por tus tacos recién hechos','Lun–Dom · 11 am – 10 pm'],
 ['promo','red','2x1','en tacos al pastor','Solo los martes'],
 ['ask','cream','¿Pastor o asada?','Comenta tu favorito 👇',['PASTOR','ASADA']],
 ['info','grn','Nuestro horario','',['Lunes a jueves · 11 am – 9 pm','Viernes y sábado · 11 am – 11 pm','Domingo · 12 pm – 8 pm']],
 ['fact','yel','¿Sabías que…?','El taco al pastor nació en México inspirado en el shawarma que trajeron inmigrantes libaneses.',''],
 ['big','red','Taco Tuesday','Todos los martes, precios especiales','Pregunta en caja'],
 ['review','cream','Lo que dicen nuestros clientes','Pega aquí la reseña de un cliente real','— Nombre del cliente'],
 ['menu','dark','Lo más pedido','',['Tacos al pastor','Burrito supremo','Quesadilla de asada','Agua de horchata']],
 ['promo','grn','$1','de descuento en tu agua fresca','Con cualquier orden de tacos'],
 ['ask','yel','¿Con o sin cebolla?','Aquí no juzgamos 😅',['CON','SIN']],
 ['big','pink','Combo familiar','12 tacos + arroz + frijoles + 4 bebidas','Ideal para el fin de semana'],
 ['info','dark','Pide para llevar','',['Llama al (000) 000-0000','Pasa por tu orden en 15 minutos','Pregunta por entrega a domicilio']],
 ['fact','cream','Hecho al momento','Nuestras tortillas se calientan al momento y la salsa se prepara cada mañana.',''],
 ['promo','yel','GRATIS','un taco en tu cumpleaños','Muestra tu identificación'],
 ['big','grn','Viernes de antojo','Termina la semana con tacos','Te esperamos'],
 ['ask','red','Elige tu salsa','¿Cuál prefieres?',['VERDE','ROJA']],
 ['menu','yel','Nuestros tacos','',['Al pastor','Asada','Carnitas','Pollo adobado']],
 ['review','dark','Gracias por tu visita','Pega aquí una reseña real o una foto de tu cliente','— Nombre del cliente'],
 ['big','cream','Detrás del mostrador','Conoce al equipo que prepara tus tacos','Pon aquí una foto de tu equipo'],
 ['promo','pink','10%','de descuento pagando en efectivo','Válido de lunes a jueves'],
 ['ask','grn','Completa la frase','"Un buen taco necesita…"',['LIMÓN','SALSA']],
 ['info','red','Encuéntranos','',['Tu dirección aquí','Estacionamiento disponible','Busca "'+NAME+'" en Google Maps']],
 ['fact','dark','Tip del taquero','Exprime el limón justo antes de comer: así el taco no se humedece.',''],
 ['big','yel','¡Nuevo en el menú!','Escribe aquí tu platillo nuevo','Disponible desde hoy'],
 ['menu','red','Para acompañar','',['Arroz rojo','Frijoles charros','Nachos con queso','Elote preparado']],
 ['promo','dark','3 x $8','tacos de la casa','Hora feliz · 3 pm – 5 pm'],
 ['ask','pink','¿Cuántos tacos te comes?','Sé honesto 😂',['3','6+']],
 ['big','grn','¡Gracias!','Por ser parte de nuestra familia taquera','Nos vemos pronto'],
 ['info','yel','Aceptamos','',['Efectivo','Tarjeta de débito y crédito','Pagos con el celular']],
 ['big','red','Fin de semana','Ven con la familia y los amigos','Sábado y domingo'],
];

const bgc = k => P[k];
const ink = k => (['dark','red','grn','pink'].includes(k) ? P.white : P.dark);
const acc = k => ({dark:P.yel, red:P.yel, grn:P.yel, pink:P.yel, cream:P.red, yel:P.red})[k];

function bunting(s, pres, k){
  const cols=[P.pink,P.yel,P.grn,P.red,P.white].filter(c=>c!==bgc(k));
  s.addShape(pres.shapes.LINE,{x:0,y:0.35,w:S,h:0,line:{color:ink(k),width:1},objectName:'Cuerda'});
  for(let i=0;i<10;i++){
    s.addShape(pres.shapes.ISOSCELES_TRIANGLE,{x:0.05+i*0.745,y:0.35,w:0.6,h:0.55,flipV:true,fill:{color:cols[i%cols.length]},line:{color:cols[i%cols.length]},objectName:'Papel picado '+(i+1)});
  }
}
function footer(s, k){
  s.addText(NAME+'   ·   '+HANDLE,{x:0.4,y:6.85,w:S-0.8,h:0.35,align:'center',fontFace:B,fontSize:12,bold:true,color:ink(k),isTextBox:true,margin:0,objectName:'Nombre y usuario'});
}

(async()=>{
  const pres=new pptxgen(); pres.defineLayout({name:'SQ',width:S,height:S}); pres.layout='SQ';
  pres.theme={headFontFace:H, bodyFontFace:B}; pres.title='30 publicaciones para Instagram — Taquería'; pres.author='Negocio Listo';
  posts.forEach((p,i)=>{
    const [t,k,title,sub,extra]=p; const s=pres.addSlide(); s.background={color:bgc(k)};
    bunting(s,pres,k);
    s.addText(String(i+1).padStart(2,'0'),{x:6.6,y:1.05,w:0.6,h:0.3,align:'right',fontFace:B,fontSize:10,color:ink(k),transparency:40,isTextBox:true,margin:0,objectName:'Número (puedes borrarlo)'});
    if(t==='big'){
      s.addText(title,{x:0.5,y:2.0,w:6.5,h:1.7,align:'center',valign:'middle',fontFace:H,fontSize:54,bold:true,color:ink(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Título'});
      s.addShape(pres.shapes.RECTANGLE,{x:3.1,y:3.85,w:1.3,h:0.08,fill:{color:acc(k)},line:{color:acc(k)},objectName:'Línea'});
      s.addText(sub,{x:0.7,y:4.1,w:6.1,h:1.0,align:'center',valign:'top',fontFace:B,fontSize:24,color:ink(k),isTextBox:true,margin:0,objectName:'Subtítulo'});
      s.addText(extra,{x:0.7,y:5.4,w:6.1,h:0.5,align:'center',fontFace:B,fontSize:18,italic:true,bold:true,color:acc(k),isTextBox:true,margin:0,objectName:'Detalle'});
    } else if(t==='promo'){
      s.addShape(pres.shapes.OVAL,{x:1.85,y:1.35,w:3.8,h:3.8,fill:{color:acc(k)},line:{color:acc(k)},objectName:'Círculo'});
      s.addText(title,{x:1.85,y:1.35,w:3.8,h:3.8,align:'center',valign:'middle',fontFace:H,fontSize:title.length>4?54:90,bold:true,color:bgc(k)===P.dark||k==='red'||k==='grn'||k==='pink'?P.dark:P.white,fit:'shrink',isTextBox:true,margin:0,objectName:'Oferta'});
      s.addText(sub,{x:0.5,y:5.25,w:6.5,h:0.7,align:'center',valign:'middle',fontFace:H,fontSize:30,bold:true,color:ink(k),isTextBox:true,margin:0,objectName:'Qué incluye'});
      s.addText(extra,{x:0.5,y:5.95,w:6.5,h:0.45,align:'center',fontFace:B,fontSize:17,italic:true,color:ink(k),isTextBox:true,margin:0,objectName:'Condiciones'});
    } else if(t==='ask'){
      s.addText(title,{x:0.5,y:1.5,w:6.5,h:1.3,align:'center',valign:'middle',fontFace:H,fontSize:44,bold:true,color:ink(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Pregunta'});
      s.addText(sub,{x:0.5,y:2.85,w:6.5,h:0.5,align:'center',fontFace:B,fontSize:20,color:ink(k),isTextBox:true,margin:0,objectName:'Invitación'});
      extra.forEach((o,j)=>{
        const x=0.75+j*3.15;
        s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y:3.75,w:2.85,h:2.3,rectRadius:0.2,fill:{color:j?acc(k):ink(k)},line:{color:j?acc(k):ink(k)},objectName:'Opción '+(j+1)});
        s.addText(o,{x,y:3.75,w:2.85,h:2.3,align:'center',valign:'middle',fontFace:H,fontSize:34,bold:true,color:bgc(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Texto opción '+(j+1)});
      });
      s.addText('o',{x:3.45,y:4.6,w:0.6,h:0.6,align:'center',valign:'middle',fontFace:B,fontSize:20,bold:true,color:ink(k),isTextBox:true,margin:0});
    } else if(t==='info' || t==='menu'){
      s.addText(title,{x:0.5,y:1.4,w:6.5,h:1.0,align:'center',valign:'middle',fontFace:H,fontSize:42,bold:true,color:ink(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Título'});
      extra.forEach((line,j)=>{
        const y=2.75+j*0.95;
        s.addShape(pres.shapes.OVAL,{x:0.9,y:y+0.18,w:0.38,h:0.38,fill:{color:acc(k)},line:{color:acc(k)},objectName:'Viñeta '+(j+1)});
        s.addText(line,{x:1.55,y,w:5.2,h:0.75,valign:'middle',fontFace:B,fontSize:22,bold:t==='menu',color:ink(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Línea '+(j+1)});
      });
    } else if(t==='fact'){
      s.addText(title,{x:0.5,y:1.5,w:6.5,h:0.9,align:'center',valign:'middle',fontFace:H,fontSize:40,bold:true,color:acc(k),isTextBox:true,margin:0,objectName:'Título'});
      s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x:0.7,y:2.6,w:6.1,h:3.6,rectRadius:0.25,fill:{color:ink(k),transparency:88},line:{color:acc(k),width:2},objectName:'Tarjeta'});
      s.addText(sub,{x:1.0,y:2.8,w:5.5,h:3.2,align:'center',valign:'middle',fontFace:B,fontSize:26,color:ink(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Dato'});
    } else if(t==='review'){
      s.addText('“',{x:0.5,y:1.1,w:6.5,h:1.3,align:'center',fontFace:H,fontSize:120,bold:true,color:acc(k),isTextBox:true,margin:0});
      s.addText(title,{x:0.5,y:2.35,w:6.5,h:0.7,align:'center',valign:'middle',fontFace:H,fontSize:28,bold:true,color:ink(k),isTextBox:true,margin:0,objectName:'Título'});
      s.addText(sub,{x:0.9,y:3.2,w:5.7,h:2.0,align:'center',valign:'middle',fontFace:B,fontSize:24,italic:true,color:ink(k),fit:'shrink',isTextBox:true,margin:0,objectName:'Reseña (pon una real)'});
      s.addText('★ ★ ★ ★ ★',{x:0.5,y:5.25,w:6.5,h:0.5,align:'center',fontFace:B,fontSize:26,color:acc(k),isTextBox:true,margin:0,objectName:'Estrellas'});
      s.addText(extra,{x:0.5,y:5.85,w:6.5,h:0.45,align:'center',fontFace:B,fontSize:16,color:ink(k),isTextBox:true,margin:0,objectName:'Cliente'});
    }
    footer(s,k);
  });
  // instrucciones
  const g=pres.addSlide(); g.background={color:P.cream};
  g.addText('Cómo usar tus 30 publicaciones',{x:0.5,y:0.5,w:6.5,h:0.8,fontFace:H,fontSize:30,bold:true,color:P.dark,isTextBox:true,margin:0,fit:'shrink'});
  const st=[['1','Ábrelo gratis','Súbelo a Google Drive y ábrelo con Google Slides, o usa PowerPoint.'],['2','Personalízalo','Cambia el nombre, @usuario, precios y horarios por los tuyos.'],['3','Descarga cada imagen','Archivo → Descargar → PNG (diapositiva actual).'],['4','Publica','Usa el texto y los hashtags de la Guía de textos. Uno al día.']];
  st.forEach(([n,t,d],j)=>{ const y=1.6+j*1.3;
    g.addShape(pres.shapes.OVAL,{x:0.5,y,w:0.75,h:0.75,fill:{color:P.red},line:{color:P.red}});
    g.addText(n,{x:0.5,y,w:0.75,h:0.75,align:'center',valign:'middle',fontFace:H,fontSize:22,bold:true,color:P.white,isTextBox:true,margin:0});
    g.addText([{text:t,options:{bold:true,fontSize:18,color:P.dark,breakLine:true}},{text:d,options:{fontSize:14,color:'4A4A4A'}}],{x:1.5,y:y-0.05,w:5.5,h:1.1,valign:'top',fontFace:B,isTextBox:true,margin:0});
  });
  g.addText('Plantillas de Negocio Listo para tu propio negocio. Nombres, precios y promociones son de ejemplo: ajústalos a los tuyos. Las reseñas deben ser de clientes reales.',{x:0.5,y:6.75,w:6.5,h:0.5,fontFace:B,fontSize:10,color:'8A8A8A',isTextBox:true,margin:0});
  await pres.writeFile({fileName:'Pack-30-Publicaciones-Taqueria.pptx'});
  require('fs').writeFileSync('posts.json',JSON.stringify(posts));
})();
