// Editable content for the portfolio page.
// Change text and image paths here; site.js renders them.

window.PORTFOLIO = {
  // Flashback rail. Entries with an image also appear as pins on the hero timeline.
  flashback: [
    { year: '2004–2010', title: 'Branding & digital media', text: 'Campaigns and web for brands in Kuala Lumpur, including RHB Simplified Internet Banking (2009).', img: '/assets/img/work/2004-branding-digital.jpg' },
    { year: '2011–2015', title: 'Wunderman Shanghai', text: 'Jaguar Land Rover China, Ford and Citibank. Land Rover Virtual Driving Experience, multi-award winning.', img: '/assets/img/work/2011-wunderman-land-rover.jpg' },
    { year: '2015–2017', title: 'Tencent smart hardware', text: 'Qlippie wearable camera and Qrobot speaker: brand, UI and the full product experience.', img: '/assets/img/work/2015-tencent-qlippie.jpg' },
    { year: '2017–2018', title: 'QQ SVIP', text: "Brand and UX for QQ's premium membership, including its 18th anniversary.", img: '/assets/img/work/2017-qq-svip.jpg' },
    { year: '2018–2019', title: 'QQ Chinese New Year', text: 'A Web3D game that reached 120M+ users, with 26x peak engagement.', img: '/assets/img/work/2018-qq-chinese-new-year.jpg' },
    { year: '2019–2020', title: 'QQ CM Show', text: '3D avatar social space, about 20M monthly users at peak.', img: '/assets/img/cases/qq/cm-show-overview.jpg' },
    { year: '2020–2021', title: 'QQ Lenses & Effects', text: 'AR, computer vision and generative AI in the QQ camera.', img: '/assets/img/cases/qq/lenses-effects-1.jpg' },
    { year: '2021–2026', title: 'WeChat Pay HK & Malaysia', text: 'Payments, rebrand, design system and the Malaysia SVF exit.', img: '/assets/img/cases/wechat-pay/app-screens.jpg' },
    { year: '2026', title: 'Studio20 · myBen', text: 'Chief Product Officer. An AI benefits platform where Ben flags and people decide.', img: '' }
  ],

  // Case study galleries, keyed by the data-set attribute on each .gal element.
  galleries: {
    qq: [
      { img: '/assets/img/cases/qq/cm-show-overview.jpg', caption: 'CM Show: build a character, dress it, decorate a room' },
      { img: '/assets/img/cases/qq/cm-show-characters-rooms.jpg', caption: 'CM Show characters and rooms' },
      { img: '/assets/img/cases/qq/cm-show-character-detail.jpg', caption: 'CM Show 3D character detail' },
      { img: '/assets/img/cases/qq/cm-show-art-pipeline.jpg', caption: 'The CM Show art pipeline, with seven technical-art roles' },
      { img: '/assets/img/cases/qq/lenses-effects-1.jpg', caption: "QQ Lenses & Effects, including a Children's Day effect" },
      { img: '/assets/img/cases/qq/lenses-effects-2.jpg', caption: 'Face and expression-driven effects' }
    ],
    wcp: [
      { img: '/assets/img/cases/wechat-pay/brand-revamp.jpg', caption: 'Brand revamp: before and after' },
      { img: '/assets/img/cases/wechat-pay/brand-out-of-home.jpg', caption: 'One brand across MTR, malls and outdoor' },
      { img: '/assets/img/cases/wechat-pay/design-system.jpg', caption: 'Design system: basic, promotional, collaboration, cross-border and animated' },
      { img: '/assets/img/cases/wechat-pay/before-after.jpg', caption: 'Before and after: campaign pages built from the system' },
      { img: '/assets/img/cases/wechat-pay/mascot-library.jpg', caption: 'Mascot library for campaigns' },
      { img: '/assets/img/cases/wechat-pay/genai-workflow.jpg', caption: 'Stable Diffusion, auto colour fill and styles in the workflow' },
      { img: '/assets/img/cases/wechat-pay/mtr-site-recce.jpg', caption: 'Site recce at MTR Lok Ma Chau for cross-boundary use cases' },
      { img: '/assets/img/cases/wechat-pay/street-bus.jpg', caption: 'Brand on the street' }
    ]
  },

  // Speaker notes, keyed by section id. Press N on the page to show them.
  notes: {
    top: 'Open with thanks. Let the timeline speak for a moment before talking.',
    about: "Thank you, Annie and Karthik. I started in computing and front-end, then branding and digital media in Kuala Lumpur. 2011 to 2015 at Wunderman Shanghai: Jaguar Land Rover, Ford, Citibank. End of 2015, Tencent: AR and AI on QQ, a 30+ team across Shenzhen, Shanghai and Seoul. Last five years: WeChat Pay HK and Malaysia, including the SVF licence exit with Bank Negara. Since November: Chief Product Officer at Studio20, leading an AI benefits platform. UOB's goal of an AI-native bank with human oversight is where my payments, AI and design-system work comes together.",
    flashback: 'A quick flashback, not the detail. Point out the thread: every stage turned complex technology into something people could feel and trust. Agency taught me brand lives in the interactive experience. Tencent gave me scale. WeChat Pay gave me regulation. Then go into the three cases.',
    cases: 'Three cases. One: AI and AR on QQ, direct AI at huge scale. Two: WeChat Pay HK, the payments case, including how we brought generative AI into the design workflow and the Malaysia licence exit. Three: what I am building now, an AI benefits platform where the AI flags and people decide.',
    qq: 'Context: 2019 to 2021, Associate Design Director on QQ social entertainment. CM Show: a 3D avatar social space inside QQ, peaking around 20 million monthly users. I set up a pipeline linking art, technical art and engineering, including a technical-art role for AI-based generative art. QQ Lenses: computer vision reacting to faces and expressions, and generative face transformations. Won the PCG Technology Breakthrough Award for generative AI in April 2021. Lesson: when AI acts on something personal, people need to preview, adjust and own the result.',
    wcp: 'Problem: Weixin Pay was a household name in the Mainland but new in Hong Kong and Malaysia. It had to feel local, simple and safe, under central-bank rules. Led product design and design ops, team of seven designers. Four chapters: one trusted brand across mall QR stands, MTR posters and the app; cross-boundary payments, plus 240 percent in a month, FiT award January 2024; the design system, minus 25 percent design-to-coding, about 35 percent more efficient campaign operations, with Stable Diffusion in the workflow and designers in control; and the Malaysia SVF licence exit at the end of 2023 with compliance, legal and Bank Negara Malaysia. Lesson: in financial products, consistency is what makes people feel safe.',
    myben: 'Keep it tentative: an early-stage AI benefits platform for an insurance broker in Malaysia, just awarded. I led product planning, UX and UI, and the brand. Problem: the global system cannot publish flexible plans and local changes wait in a global queue. Three phases on one shared record. Ben has three narrow jobs: guardrail, sentinel, predictor. Ben flags, people decide. Data stays in Malaysia under the PDPA. No results yet: review sessions, then a one-client pilot with a go or no-go gate. Same pattern I would bring to agentic features at UOB.',
    uob: "Close on UOB. You want to be an AI-native bank with trusted AI and human oversight, across five markets. My four principles map to that. Then ask: how do you see design and customer experience shaping TMRW's next chapter?"
  }
};
