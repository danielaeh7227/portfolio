# Page names, timing and speaker notes for showcase.html.
# One entry per Keynote page, in order: (id, title, minutes, [notes...])
META = [
 ("cover", "Cover", 0.5, [
  "Thank you, Annie and Karthik, for making the time today.",
  "Let me give you a short overview of my background, then walk you through the work, starting with WeChat Pay and the QQ AI cases."]),
 ("portfolio", "Design Portfolio 2026", 0.2, [
  "This is the same portfolio I shared, so you can follow along later."]),
 ("profile", "Profile", 0.7, [
  "I'm Malaysian, and I've worked across Shenzhen, Hong Kong and Kuala Lumpur. I work in English, Mandarin, Cantonese and Malay, so ASEAN is home for me.",
  "My foundation is computing: a degree in Computing for Business from Northumbria, which is why I'm comfortable working closely with engineering."]),
 ("about", "About", 1.5, [
  "I've been in product design, advertising creative and technology for over 20 years, almost 11 of them at Tencent.",
  "Whether it's payment UX, design systems or AI, my focus has always been the same: helping people recognise, trust and act.",
  "On the right is what I'd bring: cross-border and regulated UX, design systems and DesignOps, AI and AR product experience, and building multidisciplinary teams."]),
 ("tencent", "Work experience · Tencent", 1.5, [
  "End of 2015 I moved into product experience at Tencent. I started on smart hardware: Qlippie and Qrobot.",
  "Then QQ: brand and UX for QQ VIP and Game Center, and a Chinese New Year game that reached over 120 million users.",
  "As Associate Design Director I built and led a team of 30+ designers, technical artists and front-end engineers across Shenzhen, Shanghai and Seoul, and led AR and AI products such as QQ Lenses and CM Show.",
  "For the last five years I led product design and design operations for WeChat Pay in Hong Kong and Malaysia, for over 1.3 million monthly active users."]),
 ("agency", "Work experience · Agencies", 1.0, [
  "Before Tencent: branding and digital media in Kuala Lumpur, then Carat Interactive and Isobar, and senior art director at Arachnid, M&C Saatchi. Clients included Coca-Cola, MINI and OCBC, so I worked with banks early on.",
  "From 2011 to 2015 I was at Wunderman Shanghai, growing to associate creative director and creative technologist, leading digital work for Jaguar Land Rover China, Ford China and Citibank."]),
 ("brands", "Brands I've worked with", 0.3, [
  "A quick look at the brands. Note the banks: OCBC and Citibank long before WeChat Pay."]),
 ("tencent-work", "Showcases · Tencent", 0.2, [
  "Let me show the work, starting with the most relevant: WeChat Pay Hong Kong."]),
 ("wcp", "WeChat Pay HK", 1.5, [
  "Weixin Pay is a household name in the Mainland, but in Hong Kong and Malaysia we were a newer name. People needed it to feel familiar, but also local, simple and safe enough to trust with their money.",
  "I led product design and design operations with a team of seven designers. The wallet covered multi-currency payments, P2P transfers, consumer service apps and merchant acquiring."]),
 ("wcp-brand", "WeChat Pay HK · One trusted brand", 1.0, [
  "One trusted brand. Someone who saw a QR stand in a shopping mall, then a poster on the MTR, then opened the app, should feel it was one brand speaking in one voice.",
  "I also designed the Hong Kong to Mainland cross-boundary payment experience. Within a month, volume went up 240%, and it won the FiT Business Breakthrough Award in January 2024."]),
 ("wcp-system", "WeChat Pay HK · Design system", 1.5, [
  "A system that scales. Design-to-coding time dropped by about 25%, and campaign operations became around 35% more efficient.",
  "WeChat Pay HK wasn't an AI-driven product, but we did bring generative AI into how we designed it. Designers stayed in control.",
  "At the end of 2023 I led the design and communications taskforce for WeChat Pay Malaysia's SVF licence exit. That gave me a real respect for working with regulators.",
  "Lesson: in financial products, brand isn't decoration. Consistency is what makes people feel safe, and that's what makes them try a product and keep using it."]),
 ("lenses", "QQ Lenses & Effects", 1.5, [
  "2019 to 2021, AR and AI in the QQ camera.",
  "Computer vision reacted to faces and expressions, and generative effects transformed faces.",
  "Because the AI acted on something personal, trust had to be designed in: preview before sharing, retake in one tap, the person decides what to save."]),
 ("lenses-2", "QQ Lenses & Effects · Result", 0.7, [
  "The work won the PCG Technology Breakthrough Award for generative AI in April 2021.",
  "When AI acts on something personal, a face then and money now, people need to preview it, adjust it and own the result. That's the same principle behind UOB's trusted AI with human oversight."]),
 ("cmshow", "QQ CM Show", 1.5, [
  "CM Show: a 3D avatar social space inside QQ, peaking around 20 million monthly users.",
  "The problem was volume: outfits, rooms and effects, all the time, at QQ quality. I led a 30+ person team across Shenzhen, Shanghai and Seoul and set up a pipeline linking art, technical art and engineering, including a technical-art role for AI-based generative art."]),
 ("cmshow-2", "QQ CM Show · Characters", 0.3, [
  "The characters and rooms that came out of that pipeline."]),
 ("ip", "QQ IP Characters", 0.3, ["Art direction for QQ's IP characters as images and toys."]),
 ("tdw", "Tencent Design Week 2020", 0.4, ["I was Art Project Manager and Creative Director for Tencent Design Week 2020: creative strategy, spatial identity and execution."]),
 ("tdw-2", "Tencent Design Week 2020 · Event", 0.2, []),
 ("gamecenter", "QQ Game Center", 0.3, ["Creative and art direction for QQ Game Center."]),
 ("redpacket", "QQ Red Packet", 0.3, ["Experience and art direction for QQ Red Packet, money moving between friends at festival scale."]),
 ("cny", "QQ Chinese New Year Plank Game", 0.5, ["A Web3D game that scaled to 120M+ users with 26x peak engagement, and won the Tencent Best Business Breakthrough Award."]),
 ("cny-2", "QQ Chinese New Year · Art", 0.2, []),
 ("wayfinding", "Tencent China Wayfinding", 0.3, ["A wayfinding signage design system for Tencent China, from 2018 onwards."]),
 ("svip", "QQ SVIP 18th Anniversary", 0.3, ["Brand campaign for QQ SVIP's 18th anniversary."]),
 ("svip-2", "QQ SVIP 18th Anniversary · Campaign", 0.2, []),
 ("svip-dji", "QQ SVIP & DJI Mavic Air", 0.2, ["A limited-edition DJI Mavic Air for QQ SVIP members."]),
 ("qrobot", "Tencent Qrobot", 0.3, ["Qrobot, an intelligent speaker: hardware, software and the companion app."]),
 ("qrobot-2", "Tencent Qrobot · App", 0.2, []),
 ("qlippie", "Tencent Qlippie", 0.3, ["Qlippie, a dressable camera: experience, brand and app."]),
 ("qlippie-2", "Tencent Qlippie · App", 0.2, []),
 ("isux", "Tencent ISUX website", 0.2, ["The official website for Tencent's ISUX design team."]),
 ("wunderman", "Showcases · Wunderman Shanghai", 0.2, ["Before Tencent: Wunderman Shanghai, 2011 to 2015."]),
 ("lr-vde", "Land Rover Virtual Driving Experience", 0.4, ["Land Rover's Virtual Driving Experience, which won an IAB MIXX award."]),
 ("lr-hidden-light", "Land Rover Evoque Hidden Light", 0.2, []),
 ("lr-mystyle", "Land Rover Evoque MyStyle", 0.2, []),
 ("lr-nsd", "Land Rover Never Stop Discovering", 0.2, []),
 ("lr-journey", "Land Rover Always With You", 0.2, []),
 ("lr-playpark", "Land Rover Evoque's Play Park", 0.2, []),
 ("jaguar", "Jaguar China Brand Film", 0.2, []),
 ("archive", "Showcases · Archive", 0.1, ["The archive, Kuala Lumpur and Singapore agency work. Skip through unless they ask."]),
 ("lowe", "Lowe & Partners website", 0.1, []),
 ("mini", "MINI Malaysia MINI At Large", 0.1, ["MINI At Large won a Kancil award."]),
 ("clear", "Clear Shampoo", 0.1, []),
 ("cocacola", "Coca-Cola Singapore", 0.1, []),
 ("kfc-tucky", "KFC Malaysia Tucky-tucky", 0.1, []),
 ("airasia", "AirAsia Discover Macau", 0.1, []),
 ("kfc-wakeup", "KFC Malaysia Wake Up & Win", 0.1, []),
 ("mercato", "Mercato branding", 0.1, []),
 ("genting", "Genting Casinos", 0.1, []),
 ("end", "Thank you", 2.5, [
  "What I'm working on now (keep it tentative): an early-stage AI benefits platform for an insurance broker in Malaysia. Three phases, three apps on one shared record, and three narrow AI jobs: guardrail, sentinel and predictor. Ben flags, people decide. Data stays in Malaysia under the PDPA. We're validating before we scale.",
  "You want to be an AI-native bank with trusted AI and human oversight across five markets. Bounded AI roles, a human who decides, and data kept in-country is the pattern I'd bring.",
  "Karthik: Which journeys drive the most contacts, and how is design helping? What would make this hire a success in a year?",
  "Annie: How is design organised across the five markets, and where does design sit in AI decisions?",
  "Close: Is there anything in my background that gives you pause about my fit for this role?"]),
]
