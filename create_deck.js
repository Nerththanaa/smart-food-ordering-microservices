
const pptxgen = require('pptxgenjs');
const {
  imageSizingContain,
  calcTextBox,
  warnIfSlideHasOverlaps,
  warnIfSlideElementsOutOfBounds,
  safeOuterShadow,
} = require('/home/oai/skills/slides/pptxgenjs_helpers');

const path = require('path');
const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'OpenAI';
pptx.company = 'OpenAI';
pptx.subject = 'Microservices assignment deck';
pptx.title = 'Smart Food Ordering System Using Microservices Architecture';
pptx.lang = 'en-US';
pptx.theme = {
  headFontFace: 'Aptos Display',
  bodyFontFace: 'Aptos',
  lang: 'en-US'
};

const W = 13.333;
const H = 7.5;
const colors = {
  navy: '12213A',
  blue: '2E6BFF',
  teal: '0EA5A5',
  orange: 'F59E0B',
  green: '16A34A',
  purple: '7C3AED',
  red: 'DC2626',
  ink: '0F172A',
  muted: '475569',
  light: 'EEF3F8',
  card: 'FFFFFF',
  line: 'D8E2EE'
};

const shots = path.join('/mnt/data/food_ordering_microservices', 'screenshots');

function setBg(slide) {
  slide.background = { color: 'F5F8FC' };
  slide.addShape(pptx.ShapeType.rect, { x:0, y:0, w:W, h:0.38, fill:{color:colors.navy}, line:{color:colors.navy}});
}

function addTitle(slide, title, subtitle='') {
  slide.addText(title, { x:0.6, y:0.55, w:8.8, h:0.42, fontFace:'Aptos Display', fontSize:26, bold:true, color:colors.ink });
  if (subtitle) {
    slide.addText(subtitle, { x:0.6, y:0.98, w:9.2, h:0.28, fontSize:13.5, color:colors.muted });
  }
}

function addPill(slide, text, x, y, color='E4EEFF', txt='1D4ED8') {
  slide.addText(text, { x, y, w:1.9, h:0.34, fontSize:13, bold:true, color:txt, fill:{color}, margin:0.06,
    align:'center', valign:'mid', line:{color:color, transparency:100}, radius:0.17 });
}

function addCard(slide, x, y, w, h, fill='FFFFFF') {
  slide.addShape(pptx.ShapeType.roundRect, {
    x,y,w,h, rectRadius:0.08,
    fill:{color:fill},
    line:{color:colors.line, pt:1},
    shadow:safeOuterShadow('000000',0.13,45,1.5,1)
  });
}

function addBullets(slide, items, x, y, w, fs=17, color=colors.ink) {
  const runs = [];
  items.forEach((t) => {
    runs.push({ text: t, options: { bullet: { indent: fs*0.9 }, hanging: 2, breakLine: true }});
  });
  slide.addText(runs, { x, y, w, h: 2.6, fontSize: fs, color, margin:0.04, breakLine:false, valign:'top' });
}

function addServiceCard(slide, x, y, w, h, color, label, title, body) {
  addCard(slide, x, y, w, h);
  slide.addShape(pptx.ShapeType.roundRect, { x:x+0.18, y:y+0.18, w:0.64, h:0.38, fill:{color}, line:{color}, rectRadius:0.07 });
  slide.addText(label, { x:x+0.18, y:y+0.205, w:0.64, h:0.3, fontSize:15, bold:true, color:'FFFFFF', align:'center' });
  slide.addText(title, { x:x+0.95, y:y+0.16, w:w-1.1, h:0.34, fontSize:18, bold:true, color:colors.ink });
  slide.addText(body, { x:x+0.2, y:y+0.62, w:w-0.35, h:h-0.78, fontSize:14, color:colors.muted, margin:0.02 });
}


function addMiniBox(slide, x, y, w, h, fill, title, sub='') {
  slide.addShape(pptx.ShapeType.roundRect, {
    x, y, w, h, rectRadius:0.08,
    fill:{color:fill}, line:{color:fill}
  });
  slide.addText(title, { x:x+0.08, y:y+0.08, w:w-0.16, h: sub ? 0.22 : h-0.16, fontSize: sub ? 14.5 : 16, bold:true, color:'FFFFFF', align:'center', valign:'mid', margin:0.02 });
  if (sub) {
    slide.addText(sub, { x:x+0.08, y:y+0.32, w:w-0.16, h:h-0.38, fontSize:11.5, color:'FFFFFF', align:'center', valign:'mid', margin:0.02 });
  }
}

function addFooter(slide, text='Replace placeholder names with your actual group member details before submission.') {
  slide.addText(text, { x:0.6, y:7.12, w:12.1, h:0.18, fontSize:9.5, color:'6B7280', italic:true, align:'right' });
}

function notesFor(slide, text) {
  if (slide.addNotes) {
    slide.addNotes(`[Sources]\n- ${text}`);
  }
}

// Slide 1
{
  const slide = pptx.addSlide();
  setBg(slide);
  slide.addShape(pptx.ShapeType.roundRect, { x:0.58, y:0.72, w:12.2, h:6.1, fill:{color:'FFFFFF'}, line:{color:colors.line, pt:1}, rectRadius:0.1 });
  addPill(slide, 'Assignment-ready MVP', 0.84, 1.05);
  slide.addText('Smart Food Ordering System', { x:0.84, y:1.55, w:6.2, h:0.52, fontFace:'Aptos Display', fontSize:28, bold:true, color:colors.ink });
  slide.addText('Using Microservices Architecture and API Gateway', { x:0.84, y:2.08, w:6.9, h:0.42, fontSize:18, color:colors.muted });
  slide.addText('A clean minimal-viable backend that satisfies the brief with separate services, one gateway, direct endpoint access, and gateway access.', {
    x:0.84, y:2.62, w:5.6, h:1.12, fontSize:17, color:colors.ink, margin:0.02
  });
  slide.addText('Replace with actual team members:\n• Member 1 – User Service\n• Member 2 – Menu Service\n• Member 3 – Cart Service\n• Member 4 – Order Service', {
    x:0.94, y:4.52, w:4.6, h:1.3, fontSize:15, color:colors.muted
  });
  // simple right-side diagram
  slide.addShape(pptx.ShapeType.line, { x:9.82, y:2.18, w:0.0, h:0.72, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.82, y:3.47, w:-1.9, h:0.85, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.82, y:3.47, w:1.9, h:0.85, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.82, y:3.47, w:-1.9, h:1.9, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.82, y:3.47, w:1.9, h:1.9, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });

  addMiniBox(slide, 8.4, 1.28, 2.85, 0.72, colors.navy, 'Browser / Postman', 'client');
  addMiniBox(slide, 8.75, 2.86, 2.15, 0.72, colors.blue, 'API Gateway', ':8000');
  addMiniBox(slide, 6.85, 4.42, 1.75, 0.78, colors.green, 'User', ':8001');
  addMiniBox(slide, 10.95, 4.42, 1.75, 0.78, colors.orange, 'Menu', ':8002');
  addMiniBox(slide, 6.85, 5.48, 1.75, 0.78, colors.teal, 'Cart', ':8003');
  addMiniBox(slide, 10.95, 5.48, 1.75, 0.78, colors.purple, 'Order', ':8004');
  addFooter(slide, 'Prepared to align with the uploaded IT4020 assignment brief.');
  notesFor(slide, 'Assignment brief uploaded by the user: IT4020 - MTIT - Assignment 2 - 2026.pdf');
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 2
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 1 - Chosen domain and MVP scope', 'Selected domain: Smart Food Ordering System');
  addCard(slide, 0.62, 1.45, 5.1, 5.1);
  addPill(slide, 'Why this domain?', 0.9, 1.72, 'E6F7F7', '0F766E');
  addBullets(slide, [
    'A real-world business scenario that is easy to explain in a viva or demo.',
    'Business capabilities separate naturally into users, menu, cart, and orders.',
    'Shows clearly why an API gateway is needed when services run on different ports.',
    'Simple enough for an MVP, but still looks like an industry-style backend.'
  ], 0.92, 2.2, 4.35, 16.5);
  addCard(slide, 5.95, 1.45, 6.75, 5.1);
  addPill(slide, 'MVP journey', 6.22, 1.72, 'FFF3D8', 'B45309');
  slide.addText('Minimal viable product scope', { x:6.25, y:2.18, w:3.3, h:0.28, fontSize:18, bold:true, color:colors.ink });
  slide.addText('• User registration and login\n• Menu listing and management\n• Cart creation and item handling\n• Order placement and tracking', {
    x:6.3, y:2.52, w:3.55, h:1.0, fontSize:16, color:colors.muted
  });
  slide.addShape(pptx.ShapeType.line, { x:7.35, y:4.75, w:1.0, h:0.0, line:{color:'B9C6D8', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:8.95, y:4.75, w:1.0, h:0.0, line:{color:'B9C6D8', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:10.55, y:4.75, w:1.0, h:0.0, line:{color:'B9C6D8', pt:2, endArrowType:'triangle'} });

  addMiniBox(slide, 6.45, 4.28, 1.2, 0.74, colors.green, '1', 'Register');
  addMiniBox(slide, 8.05, 4.28, 1.2, 0.74, colors.orange, '2', 'Browse');
  addMiniBox(slide, 9.65, 4.28, 1.2, 0.74, colors.teal, '3', 'Cart');
  addMiniBox(slide, 11.25, 4.28, 1.2, 0.74, colors.purple, '4', 'Checkout');
  addFooter(slide);
  notesFor(slide, 'Project design prepared by the assistant from the user-provided assignment brief.');
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 3
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 2 - Microservices identified', 'Four services implemented across a three-member team, plus the gateway');
  addServiceCard(slide, 0.72, 1.55, 5.9, 1.5, colors.green, 'USR', 'User Service', 'Register users, log in users, retrieve profiles, and update basic account details. Port 8001.');
  addServiceCard(slide, 6.72, 1.55, 5.9, 1.5, colors.orange, 'MNU', 'Menu Service', 'Maintain food items. Supports listing, viewing, creating, updating, and deleting menu entries. Port 8002.');
  addServiceCard(slide, 0.72, 3.25, 5.9, 1.5, colors.teal, 'CRT', 'Cart Service', 'Create carts, add items, remove items, view cart contents, and clear carts after checkout. Port 8003.');
  addServiceCard(slide, 6.72, 3.25, 5.9, 1.5, colors.purple, 'ORD', 'Order Service', 'Create confirmed orders from cart items, list user orders, and update status. Port 8004.');
  addCard(slide, 0.72, 4.98, 12.0, 1.58, 'F8FBFF');
  addPill(slide, 'Shared integration layer', 0.98, 5.25);
  addMiniBox(slide, 1.02, 5.68, 1.8, 0.68, colors.blue, 'API Gateway', ':8000');
  slide.addText('Suggested contribution mapping:\n• Member 1 – User Service\n• Member 2 – Menu Service\n• Member 3 – Cart Service\n• Member 4 – Order Service\n• Shared – Gateway, integration, testing, screenshots, slides', {
    x:3.1, y:5.36, w:4.3, h:1.1, fontSize:14.5, color:colors.muted
  });
  slide.addText('Why the split works', { x:8.0, y:5.34, w:2.6, h:0.28, fontSize:18, bold:true, color:colors.ink });
  slide.addText('Each service owns one business capability, one API surface, and one data store, which makes both modular design and individual contribution easy to show.', {
    x:8.0, y:5.68, w:4.15, h:0.72, fontSize:14.5, color:colors.muted
  });
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 4
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 3 - Why the API Gateway is needed', 'The gateway solves the “too many ports” problem required in the brief');
  addCard(slide, 0.72, 1.5, 5.85, 5.05);
  addPill(slide, 'Without gateway', 1.0, 1.78, 'FFE8E8', 'B91C1C');
  slide.addText('The client must know every service URL and port', { x:1.0, y:2.18, w:4.8, h:0.3, fontSize:20, bold:true, color:colors.ink });
  slide.addText('Browser / Postman', { x:2.05, y:2.82, w:2.9, h:0.3, fontSize:18, bold:true, color:colors.ink, align:'center' });
  slide.addShape(pptx.ShapeType.line, { x:3.05, y:3.18, w:-1.3, h:0.95, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:3.2, y:3.18, w:0.0, h:0.95, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:3.35, y:3.18, w:1.3, h:0.95, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:3.5, y:3.18, w:2.6, h:0.95, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  addMiniBox(slide, 0.95, 4.18, 1.05, 0.7, colors.green, 'User', ':8001');
  addMiniBox(slide, 2.25, 4.18, 1.05, 0.7, colors.orange, 'Menu', ':8002');
  addMiniBox(slide, 3.55, 4.18, 1.05, 0.7, colors.teal, 'Cart', ':8003');
  addMiniBox(slide, 4.85, 4.18, 1.05, 0.7, colors.purple, 'Order', ':8004');

  addCard(slide, 6.78, 1.5, 5.85, 5.05);
  addPill(slide, 'With gateway', 7.06, 1.78, 'E8F3FF', '1D4ED8');
  slide.addText('The client uses only one base URL: localhost:8000', { x:7.06, y:2.18, w:5.0, h:0.3, fontSize:20, bold:true, color:colors.ink });
  slide.addText('Browser / Postman', { x:8.48, y:2.82, w:2.7, h:0.3, fontSize:18, bold:true, color:colors.ink, align:'center' });
  slide.addShape(pptx.ShapeType.line, { x:9.35, y:3.18, w:0.0, h:0.56, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.35, y:4.28, w:-1.9, h:0.62, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.35, y:4.28, w:-0.65, h:0.62, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.35, y:4.28, w:0.65, h:0.62, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:9.35, y:4.28, w:1.9, h:0.62, line:{color:'B8C4D6', pt:2, endArrowType:'triangle'} });
  addMiniBox(slide, 8.3, 3.76, 2.1, 0.72, colors.blue, 'API Gateway', ':8000');
  addMiniBox(slide, 7.0, 5.0, 1.05, 0.7, colors.green, 'User', '');
  addMiniBox(slide, 8.35, 5.0, 1.05, 0.7, colors.orange, 'Menu', '');
  addMiniBox(slide, 9.7, 5.0, 1.05, 0.7, colors.teal, 'Cart', '');
  addMiniBox(slide, 11.05, 5.0, 1.05, 0.7, colors.purple, 'Order', '');
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 5
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 4 - System architecture', 'All services stay independent, but the client sees one entry point');
  slide.addShape(pptx.ShapeType.line, { x:6.68, y:1.9, w:0.0, h:0.55, line:{color:'BBC8D9', pt:2.2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:6.68, y:3.02, w:-3.45, h:0.95, line:{color:'BBC8D9', pt:2.2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:6.68, y:3.02, w:-1.15, h:0.95, line:{color:'BBC8D9', pt:2.2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:6.68, y:3.02, w:1.15, h:0.95, line:{color:'BBC8D9', pt:2.2, endArrowType:'triangle'} });
  slide.addShape(pptx.ShapeType.line, { x:6.68, y:3.02, w:3.45, h:0.95, line:{color:'BBC8D9', pt:2.2, endArrowType:'triangle'} });

  addMiniBox(slide, 5.1, 1.2, 3.15, 0.72, colors.navy, 'Browser / Postman', 'client');
  addMiniBox(slide, 5.55, 2.4, 2.25, 0.72, colors.blue, 'API Gateway', ':8000');
  addMiniBox(slide, 0.95, 4.0, 2.4, 0.92, colors.green, 'User Service', 'register, login, profile');
  addMiniBox(slide, 3.95, 4.0, 2.4, 0.92, colors.orange, 'Menu Service', 'food item management');
  addMiniBox(slide, 6.95, 4.0, 2.4, 0.92, colors.teal, 'Cart Service', 'cart and items');
  addMiniBox(slide, 9.95, 4.0, 2.4, 0.92, colors.purple, 'Order Service', 'checkout and status');
  addCard(slide, 0.92, 5.55, 11.7, 0.84, 'F8FBFF');
  slide.addText('Request flow: client sends one request to the gateway → gateway selects the correct route prefix → the target microservice processes the request → response returns to the client.', {
    x:1.15, y:5.84, w:11.2, h:0.26, fontSize:15.2, color:colors.ink, align:'center'
  });
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 6
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 4 - Project structure, stack, and ports', 'The solution uses a clean folder structure with separate services and one gateway');
  addCard(slide, 0.72, 1.45, 6.2, 5.7);
  addPill(slide, 'Folder structure', 0.98, 1.72, 'E8F3FF', '1D4ED8');
  const tree = [
    'food_ordering_microservices/',
    '├── api-gateway/',
    '├── user-service/app/main.py',
    '├── menu-service/app/main.py',
    '├── cart-service/app/main.py',
    '├── order-service/app/main.py',
    '├── screenshots/',
    '├── README.md',
    '├── PHASE_1_TO_6_GUIDE.md',
    '├── start_all.sh',
    '└── docker-compose.yml'
  ].join('\n');
  slide.addText(tree, { x:1.0, y:2.18, w:5.58, h:4.55, fontFace:'Courier New', fontSize:16.5, color:colors.ink, fill:{color:'F8FBFF'}, line:{color:'E2E8F0', pt:1}, margin:0.18 });
  addCard(slide, 7.12, 1.45, 5.5, 5.7);
  addPill(slide, 'Technology stack', 7.38, 1.72, 'E6F7F7', '0F766E');
  slide.addText('FastAPI + Uvicorn\nSQLite per service\nHTTPX for gateway proxying\nAuto-generated OpenAPI / Swagger docs', {
    x:7.4, y:2.18, w:4.9, h:1.3, fontSize:18, bold:true, color:colors.ink
  });
  slide.addText('Ports used in the final MVP', { x:7.4, y:3.78, w:3.2, h:0.3, fontSize:18, bold:true, color:colors.ink });
  slide.addText('• Gateway → 8000\n• User → 8001\n• Menu → 8002\n• Cart → 8003\n• Order → 8004', {
    x:7.48, y:4.12, w:2.8, h:1.2, fontSize:16, color:colors.muted
  });
  slide.addText('Direct Swagger URLs', { x:9.8, y:3.78, w:2.2, h:0.3, fontSize:18, bold:true, color:colors.ink });
  slide.addText('• :8001/api/users/docs\n• :8002/api/menu/docs\n• :8003/api/cart/docs\n• :8004/api/orders/docs', {
    x:9.88, y:4.12, w:2.4, h:1.25, fontSize:14.5, color:colors.muted
  });
  slide.addText('Gateway URLs', { x:9.8, y:5.65, w:2.0, h:0.3, fontSize:18, bold:true, color:colors.ink });
  slide.addText('• :8000/api/users/docs\n• :8000/api/menu/docs\n• :8000/api/cart/docs\n• :8000/api/orders/docs', {
    x:9.88, y:5.98, w:2.45, h:1.0, fontSize:14.5, color:colors.muted
  });
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 7
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 4 and 5 - Working solution evidence', 'The services were started successfully and tested with one end-to-end demo flow');
  addCard(slide, 0.62, 1.45, 8.25, 5.7);
  slide.addImage({ path: path.join(shots, 'terminal_running_solution.png'), ...imageSizingContain(path.join(shots, 'terminal_running_solution.png'), 0.78, 1.68, 7.95, 5.25) });
  addCard(slide, 9.02, 1.45, 3.7, 5.7);
  addPill(slide, 'Demo flow used', 9.26, 1.72, 'FFF3D8', 'B45309');
  addBullets(slide, [
    'Register one sample user.',
    'Read menu item 1 from the Menu Service.',
    'Create a cart for the user.',
    'Add the menu item to the cart.',
    'Read cart details directly and via gateway.',
    'Checkout and create order 1.',
    'Read order details directly and via gateway.'
  ], 9.25, 2.18, 2.95, 15);
  slide.addText('This gives concrete evidence that the final solution runs without build or runtime errors and that the APIs are reachable both directly and through the gateway.', {
    x:9.25, y:5.83, w:2.95, h:0.88, fontSize:13.5, color:colors.muted
  });
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// helper for screenshot grids
function addScreenshotGrid(slide, files, labels, x0, y0, boxW, boxH, cols=2, gapX=0.28, gapY=0.28) {
  for (let i = 0; i < files.length; i++) {
    const col = i % cols;
    const row = Math.floor(i / cols);
    const x = x0 + col * (boxW + gapX);
    const y = y0 + row * (boxH + gapY);
    addCard(slide, x, y, boxW, boxH);
    slide.addImage({ path: path.join(shots, files[i]), ...imageSizingContain(path.join(shots, files[i]), x+0.07, y+0.07, boxW-0.14, boxH-0.34) });
    slide.addText(labels[i], { x:x+0.12, y:y+boxH-0.24, w:boxW-0.24, h:0.14, fontSize:9.8, color:colors.muted, align:'center' });
  }
}

// Slide 8
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 5 - Native Swagger URLs accessed directly', 'Each service exposes its own Swagger/OpenAPI documentation on its native port');
  addScreenshotGrid(slide,
    ['user_docs_direct.png','menu_docs_direct.png','cart_docs_direct.png','orders_docs_direct.png'],
    ['User Service direct docs', 'Menu Service direct docs', 'Cart Service direct docs', 'Order Service direct docs'],
    0.62, 1.45, 6.0, 2.62, 2, 0.22, 0.22
  );
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 9
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 5 - The same Swagger views through the API Gateway', 'The gateway allows the client to access the same services through one public entry point');
  addScreenshotGrid(slide,
    ['user_docs_gateway.png','menu_docs_gateway.png','cart_docs_gateway.png','orders_docs_gateway.png'],
    ['User docs via gateway', 'Menu docs via gateway', 'Cart docs via gateway', 'Order docs via gateway'],
    0.62, 1.45, 6.0, 2.62, 2, 0.22, 0.22
  );
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 10
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 5 - Endpoints called directly', 'Direct responses from the running services on their own ports');
  addScreenshotGrid(slide,
    ['user_response_direct.png','menu_response_direct.png','cart_response_direct.png','orders_response_direct.png'],
    ['GET /api/users/1', 'GET /api/menu/items/1', 'GET /api/cart/1', 'GET /api/orders/1'],
    0.62, 1.45, 6.0, 2.62, 2, 0.22, 0.22
  );
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 11
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 5 - The same endpoints called via the API Gateway', 'The JSON payload remains consistent while the gateway hides internal service ports');
  addScreenshotGrid(slide,
    ['user_response_gateway.png','menu_response_gateway.png','cart_response_gateway.png','orders_response_gateway.png'],
    ['GET /api/users/1 through :8000', 'GET /api/menu/items/1 through :8000', 'GET /api/cart/1 through :8000', 'GET /api/orders/1 through :8000'],
    0.62, 1.45, 6.0, 2.62, 2, 0.22, 0.22
  );
  addFooter(slide);
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

// Slide 12
{
  const slide = pptx.addSlide();
  setBg(slide);
  addTitle(slide, 'Phase 6 - Final contribution slide and conclusion', 'Use this slide exactly as your final closing section');
  addCard(slide, 0.72, 1.45, 6.0, 5.75);
  addPill(slide, 'Contribution mapping', 1.0, 1.72, 'E8F3FF', '1D4ED8');
  slide.addText('3-member contribution format', { x:1.0, y:2.18, w:4.0, h:0.26, fontSize:18, bold:true, color:colors.ink });
  slide.addText('• Member 1 – User Service implementation\n• Member 2 – Menu Service implementation\n• Member 3 – Cart Service implementation\n• Member 4 – Order Service implementation\n• Shared – API Gateway, testing, screenshots, and slide preparation', {
    x:1.05, y:2.58, w:5.0, h:1.6, fontSize:16, color:colors.muted
  });
  slide.addText('Viva-ready points', { x:1.0, y:4.55, w:2.4, h:0.26, fontSize:18, bold:true, color:colors.ink });
  slide.addText('• Why this domain?\n• Why microservices instead of one backend?\n• Why the gateway matters?\n• How was work divided?', {
    x:1.05, y:4.9, w:4.5, h:1.05, fontSize:16, color:colors.muted
  });

  addCard(slide, 6.95, 1.45, 5.65, 5.75);
  addPill(slide, 'Conclusion', 7.2, 1.72, 'E6F7F7', '0F766E');
  slide.addText('This project satisfies the assignment because it includes:', { x:7.2, y:2.18, w:4.4, h:0.32, fontSize:18, bold:true, color:colors.ink });
  addBullets(slide, [
    'A real-world business domain.',
    'A brief description of identified microservices.',
    'A clear explanation of the need for an API gateway.',
    'A working multi-service backend with no runtime errors during demo.',
    'Native Swagger captures and the same access through the gateway.',
    'Direct endpoint responses and gateway endpoint responses.',
    'Visible contribution mapping for a three-member group.'
  ], 7.2, 2.6, 4.65, 15);
  slide.addText('Next step before submission: replace the placeholder names, run the project once on your own machine, and confirm the URLs in the screenshots match your environment.', {
    x:7.2, y:6.25, w:4.55, h:0.55, fontSize:12.5, color:colors.muted
  });
  addFooter(slide, 'Final check: update group names and verify the deck screenshots match your final local run.');
  warnIfSlideHasOverlaps(slide, pptx); warnIfSlideElementsOutOfBounds(slide, pptx);
}

const out = '/mnt/data/food_ordering_microservices/Smart_Food_Ordering_System_Microservices_Deck.pptx';
pptx.writeFile({ fileName: out });
