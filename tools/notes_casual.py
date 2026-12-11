# Speaker notes for the case studies, synced from the Speaker Notes doc. Edit, then run tools/build_cases.py.
NOTES = {
 "qq": [
  "This is my first direct-AI case from Tencent.",
  "QQ Lenses & Effects, QQ in-app camera effects, and CM Show, a built-in 2D and 3D virtual social space.",
  "So the QQ users can take photos with special effects, create their own avatar, interact with other users, within the virtual space, get to customize their avatar and room.",
  "The user group is mostly teenagers and students, they're hungry for new features, so we kept on creating new things for them to try on.",
  "By the way, QQ is the 2nd largest instant messaging app in China, around 500 million MAU."
 ],
 "qq-s": [
  "So before WeChat Pay overseas, I spent a good few years in the QQ ecosystem.",
  "From 2020 to 2021, I was Associate Design Director in Social Networking Design, leading the end-to-end design for our AR, AI and computer-vision product spinoffs, which also includes interactive IP experiences."
 ],
 "qq-t": [
  "The camera used computer vision to track faces and expressions, so the effects reacted to what you did.",
  "During this period, AI technology was still very new, so we were using some neural network training models and transformers to produce the outcomes, it had to be designed in from the start.",
  "Users preview and adjust the AI generated result, so some consent works undergo before sharing."
 ],
 "qq-a2": [
  "The same team that also built CM Show, QQ's 2D and 3D social space.",
  "I led the team of 30+ designers, technical artists and engineers across Shenzhen, Shanghai and Seoul, so I set up one pipeline that linked art, technical art and engineering.",
  "One of the technical-art roles was dedicated to AI-based generative art and creative shading, next to others for shaders, simulation, asset management and build tools."
 ],
 "qq-r": [
  "The work won the Tencent PCG Business Group Technology Breakthrough Award in April 2021.",
  "CM Show peaked at about 20 million monthly users, and the pipeline meant we could produce assets faster and update more often."
 ],
 "qq-k": [
  "Just to put some numbers on it: As I've mentioned before, I led a team of 30+ designers, technical artists and front-end engineers across Shenzhen, Shanghai and Seoul.",
  "Together we delivered over 1,100 digital assets.",
  "And selling custom items brought in about 1.1 million yuan a month on average."
 ],
 "qq-l": [
  "Looking back, what strikes me is how fast AI has moved, from face tracking and early generative effects then, to what it can do today.",
  "But one thing hasn't changed: productivity in digital asset creation comes from a streamlined pipeline.",
  "That's what lets a team move fast and still stay efficient.",
  "AI will keep changing, so we can build the pipelines and the guardrails that let the team deliver efficiently and safely."
 ],
 "wcp": [
  "This is my 2nd case, WeChat Pay overseas, mainly for Hong Kong and Malaysia markets, from 2021 to 2026.",
  "There was lots of misunderstandings between Weixin Pay and WeChat Pay, one for China domestic market, another one for overseas markets.",
  "So I led a team of 7 designers on the rebranding, product design and design operations for the e-Wallets, cross border payment and some other in-app applications enhancement."
 ],
 "wcp-ds1": [
  "To back up the design system, we actually built two sets of systems.",
  "The first one is for branding and marketing communications: basic, promotional, collaboration, cross-border and animated designs.",
  "So whether it's a QR stand, a poster or a campaign, it all speaks with one voice.",
  "My part was defining how the system was structured, and leading the team that built it and kept it up to date.",
  "And I have done the overall of rebranding to make the brand more recognizable and connected to the users."
 ],
 "wcp-ds2": [
  "And this is our UX design system, covering everything from the basics like eKYC, to the different features, to our daily and festive promotions.",
  "It cut design-to-coding time by about 25%, as we've built a design system of components and tokens in Figma, which increased the usability and reusability.",
  "Here I led product design and design operations, working closely with the product and engineering teams in Shenzhen."
 ],
 "wcp-rp": [
  "We also wanted the brand to feel more emotional, so we did themed campaigns that brought in local cultural elements.",
  "Red packets were a big one.",
  "Every year we designed around 30 covers for people to choose from.",
  "I set the creative direction for each year's collection and led the designers through it, so every cover still felt like WeChat Pay HK, local culture related.",
  "And we've used AI tool aided pipeline to deliver most of the designs here."
 ],
 "wcp-truck": [
  "This is our Chinese New Year truck, for the Tiger year in 2022.",
  "We wanted it to be fun, so the mascot rides on a crouching New Year Tiger.",
  "We took it all the way from concept to the full vehicle wrap and the production artwork.",
  "I led the concept and art direction, and went through the production files with the team before printing."
 ],
 "wcp-ds3": [
  "We also built a lot of standard templates so we could adapt quickly, for coupons and for promotions with partner banks.",
  "So a new campaign starts from a template, not a blank page, and offers look consistent across merchants and partners.",
  "I set the template rules, so the team could turn campaigns around quickly.",
  "It took around 3 days to get each campaign roll out."
 ],
 "wcp-ds4": [
  "All of this lived in one design archive in Figma, with the full component library.",
  "That gave designers one place to start from, and engineers one place to build from.",
  "I ran it as part of design operations, so the library always stayed current."
 ],
 "wcp-steps": [
  "We also cut down the number of steps, especially in our engagement campaigns, so taking part felt quicker and easier.",
  "I went through the flows with product and took out the steps that weren't adding value.",
  "This is one of the campaigns that we've done, and it simulates the Japanese capsule machine, Gatchapon mechanism to get merchant vouchers and cashback for the rewards."
 ],
 "wcp-ai": [
  "WeChat Pay HK wasn't an AI-first product, but we did use AI in four places.",
  "Up front, a customer service chatbot for everyday questions, this one we actually worked with group customer service team to guardrail the information generated via AI workflow.",
  "Behind the scenes, we worked with Tencent AI Lab on ID card recognition for eKYC.",
  "We fed it a lot of our own data, creating lots of different use cases, and accuracy went from 87% to 95%.",
  "Every failed scan is someone who might give up, or a case for manual review.",
  "In the data, a simple, data-driven recommendation of where to pay, what to eat, where to shop based on user's preference and payment behavior, so it increased 23% of next purchase.",
  "And in the design team, an AI pipeline, multiple LLMs with ControlNet, on top of the design system and asset library.",
  "The AI actually gave us options, and the designers chose, refined and checked them.",
  "It saved about 35% of man-hours, and we put that time back into design thinking and concepts."
 ],
 "wcp-r": [
  "Here is recap of the numbers.",
  "Over 1.3 million monthly active users, previously from 600 thousand since 2021.",
  "The eKYC accuracy went from 87% to 95%.",
  "Man-hours down 35% with the AI design pipeline.",
  "Design-to-coding time down 25%.",
  "Cross-boundary volume up 240% for the month before Chinese New Year.",
  "On Malaysia: at the end of 2023 I led the design and communications taskforce for the WeChat Pay Malaysia SVF licence exit.",
  "We worked hand in hand with compliance, legal and Bank Negara Malaysia, so that what we told users, and when, matched exactly what the regulator expected.",
  "And the WeChat Pay Malaysia SVF exit, completed successfully.",
  "Coming from design and tech, that gave me a lot of respect for working with regulators."
 ]
}
