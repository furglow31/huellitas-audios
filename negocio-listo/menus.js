const pptxgen = require('pptxgenjs');
const designs = [
 { file:'menu-taqueria', bg:'FFFFFF', dark:'2B1D16', acc:'C0392B', acc2:'F4B942', soft:'FBEFE9',
   name:'Taquería El Sabor', tag:'Tacos al estilo de casa · Hechos al momento', head:'Cambria', body:'Calibri',
   secs:[['Tacos',[['Al pastor','Piña, cebolla y cilantro','$2.50'],['Asada','Res a la parrilla','$3.00'],['Carnitas','Cerdo dorado y jugoso','$3.00'],['Pollo','Adobado con chile guajillo','$2.75']]],
         ['Burritos y más',[['Burrito supremo','Arroz, frijol, queso y tu carne','$11.00'],['Quesadilla','Tortilla de harina y queso','$8.50'],['Torta','Pan telera, frijol y aguacate','$10.00']]],
         ['Bebidas',[['Agua fresca','Horchata, jamaica o tamarindo','$3.50'],['Refresco','De vidrio','$3.00']]]]},
 { file:'menu-cafe', bg:'FFFFFF', dark:'3E2723', acc:'8D5B3F', acc2:'D9A441', soft:'F3ECE7',
   name:'Café La Esquina', tag:'Café de especialidad · Pan recién horneado', head:'Bookman Old Style', body:'Calibri',
   secs:[['Café',[['Espresso','Doble shot','$3.00'],['Latte','Con leche vaporizada','$4.75'],['Café de olla','Canela y piloncillo','$4.00'],['Cold brew','Infusión de 18 horas','$5.00']]],
         ['Panadería',[['Concha','Vainilla o chocolate','$2.50'],['Croissant','Mantequilla','$3.75'],['Pan de elote','Receta de la casa','$4.00']]],
         ['Desayunos',[['Chilaquiles','Verdes o rojos, con huevo','$11.50'],['Bagel','Con queso crema','$5.50']]]]},
 { file:'menu-restaurante', bg:'FFFFFF', dark:'0F4C5C', acc:'C8452F', acc2:'7FD1C7', soft:'EAF4F5',
   name:'Restaurante Doña Rosa', tag:'Comida casera para toda la familia', head:'Century Schoolbook', body:'Arial',
   secs:[['Entradas',[['Guacamole','Con totopos de la casa','$8.00'],['Sopa del día','Pregunta por la de hoy','$6.50']]],
         ['Platos fuertes',[['Pollo en mole','Con arroz y tortillas','$15.00'],['Carne asada','Con frijoles charros','$17.00'],['Enchiladas','Verdes, rojas o suizas','$13.50'],['Pescado a la plancha','Con ensalada','$16.00']]],
         ['Postres',[['Flan','Napolitano','$5.00'],['Pastel tres leches','Porción','$5.50']]]]},
];
(async()=>{
for (const D of designs){
  const pres=new pptxgen(); pres.defineLayout({name:'LETTER',width:8.5,height:11}); pres.layout='LETTER';
  pres.theme={headFontFace:D.head, bodyFontFace:D.body}; pres.title=D.name+' — Plantilla de menú'; pres.author='Negocio Listo';
  const s=pres.addSlide(); s.background={color:D.bg};
  s.addShape(pres.shapes.RECTANGLE,{x:0,y:0,w:8.5,h:2.3,fill:{color:D.dark},objectName:'Encabezado'});
  s.addShape(pres.shapes.OVAL,{x:3.65,y:0.25,w:1.2,h:1.2,fill:{color:D.acc2},objectName:'Logo'});
  s.addText('TU\nLOGO',{x:3.65,y:0.25,w:1.2,h:1.2,align:'center',valign:'middle',fontFace:D.body,fontSize:12,bold:true,color:D.dark,isTextBox:true,objectName:'Texto logo'});
  s.addText(D.name,{x:0.5,y:1.45,w:7.5,h:0.55,align:'center',fontFace:D.head,fontSize:30,bold:true,color:'FFFFFF',isTextBox:true,margin:0,objectName:'Nombre del negocio'});
  s.addText(D.tag,{x:0.5,y:1.95,w:7.5,h:0.3,align:'center',fontFace:D.body,fontSize:13,italic:true,color:D.acc2,isTextBox:true,margin:0,objectName:'Eslogan'});
  let y=2.65;
  for(const [title,items] of D.secs){
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x:0.5,y:y,w:7.5,h:0.45,fill:{color:D.soft},rectRadius:0.08,objectName:'Fondo sección '+title});
    s.addText(title.toUpperCase(),{x:0.7,y:y,w:7.1,h:0.45,valign:'middle',fontFace:D.head,fontSize:17,bold:true,color:D.acc,charSpacing:2,isTextBox:true,margin:0,objectName:'Sección '+title});
    y+=0.6;
    for(const [n,desc,p] of items){
      s.addText([{text:n,options:{bold:true,fontSize:14,color:D.dark,breakLine:true}},{text:desc,options:{fontSize:11,color:'6B6B6B'}}],{x:0.7,y:y,w:5.8,h:0.5,valign:'top',fontFace:D.body,isTextBox:true,margin:0,objectName:'Platillo '+n});
      s.addText(p,{x:6.4,y:y,w:1.5,h:0.3,align:'right',fontFace:D.head,fontSize:15,bold:true,color:D.acc,isTextBox:true,margin:0,objectName:'Precio '+n});
      y+=0.55;
    }
    y+=0.12;
  }
  s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x:0.5,y:10.0,w:7.5,h:0.65,fill:{color:D.dark},rectRadius:0.1,objectName:'Pie'});
  s.addText('📍 Tu dirección aquí   ·   📞 (000) 000-0000   ·   🕒 Lun–Dom 9 am – 9 pm',{x:0.6,y:10.0,w:7.3,h:0.65,align:'center',valign:'middle',fontFace:D.body,fontSize:11,color:'FFFFFF',isTextBox:true,margin:0,objectName:'Datos de contacto'});
  // instructions slide
  const g=pres.addSlide(); g.background={color:'FFFFFF'};
  g.addText('Cómo editar tu menú',{x:0.6,y:0.6,w:7.3,h:0.8,fontFace:D.head,fontSize:32,bold:true,color:D.dark,isTextBox:true,margin:0});
  const steps=[['1','Ábrelo gratis','Súbelo a Google Drive y ábrelo con Google Slides, o usa PowerPoint.'],['2','Cambia los textos','Haz clic en el nombre, los platillos y los precios y escribe los tuyos.'],['3','Pon tu logo','Borra el círculo "TU LOGO" e inserta tu imagen (Insertar → Imagen).'],['4','Exporta','Archivo → Descargar → PDF para imprimir, o PNG para Instagram y WhatsApp.']];
  let yy=1.8;
  for(const [n,t,d] of steps){
    g.addShape(pres.shapes.OVAL,{x:0.6,y:yy,w:0.8,h:0.8,fill:{color:D.acc}});
    g.addText(n,{x:0.6,y:yy,w:0.8,h:0.8,align:'center',valign:'middle',fontFace:D.head,fontSize:24,bold:true,color:'FFFFFF',isTextBox:true,margin:0});
    g.addText([{text:t,options:{bold:true,fontSize:18,color:D.dark,breakLine:true}},{text:d,options:{fontSize:14,color:'4A4A4A'}}],{x:1.7,y:yy-0.05,w:6.2,h:1.1,valign:'top',fontFace:D.body,isTextBox:true,margin:0});
    yy+=1.45;
  }
  g.addText('Plantilla de Negocio Listo · Uso para tu propio negocio. Los nombres y precios son de ejemplo.',{x:0.6,y:10.1,w:7.3,h:0.4,fontFace:D.body,fontSize:10,color:'8A8A8A',isTextBox:true,margin:0});
  await pres.writeFile({fileName:D.file+'.pptx'});
}
})();
