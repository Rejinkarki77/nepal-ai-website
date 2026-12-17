# -*- coding: utf-8 -*-
"""Every word on the site, English and Nepali. Edit here, then run: python site-src/build.py
<em> marks the coral italic words."""

KEYS = ['software', 'web', 'ai', 'saas', 'shop', 'seen']  # order on the services page
FEATURED = ['web', 'ai']  # the two on the home page: what we can show working today

# Put the real numbers here (digits only, with 977 in front). The links appear by themselves once they are filled in.
WHATSAPP = ''
PHONE = ''

EN = dict(
 lang='en', root='/', other='/ne/', other_label='नेपाली', other_lang='ne', skip='Skip to content', menu='Menu', nav_label='Main navigation',
 nav=[('Home', ''), ('Services', 'services/'), ('Work', '@/portfolio/'), ('About', 'about/')], talk='Let’s talk', contact='Contact',
 place='Bhaktapur, Nepal', foot='Independent technology company &nbsp;/&nbsp; Bhaktapur, Nepal', privacy='Privacy',
 for_label='AI automation for', for_=[('Bakeries', '@/for/bakeries/'), ('Cafes', '@/for/cafes/'), ('Restaurants', '@/for/restaurants/'), ('Hotels', '@/for/hotels/')],
 home_title='Nexaflow | Websites & AI WhatsApp Replies in Bhaktapur, Nepal',
 home_desc='We build websites and AI helpers that answer your customers on WhatsApp, Messenger and Instagram — for cafes, shops and hotels in Nepal. Based in Bhaktapur.',
 eyebrow='Welcome to Nexaflow &nbsp;/&nbsp; Bhaktapur, Nepal', h1='Never miss <em>a customer.</em>',
 line='We build websites and AI helpers that answer your customers on WhatsApp, Messenger and Instagram, for cafes, shops and hotels in Nepal.',
 chat=('AI assistant', 'Example chat', 'Table for 4 tonight?', 'Yes, at 7 pm. Shall I book it?', 'Yes please', 'Booked. See you at 7.'), pause='Pause motion', play='Play motion',
 explore='Explore services', talk_us='Talk to us', art=('Nexaflow &nbsp;/&nbsp; Field study', 'Fig. 01', 'Systems in flow', '27.67° N &nbsp; 85.43° E'),
 feat_e='What we do', feat='Featured services.', all='View all six services',
 work_e='Live work', work='Built, online, in use.', work_all='See the work', visit='Visit the website',
 works=[('atomy', 'Atomy Essence Nepal', 'A skin care store in English and Nepali, with ordering on WhatsApp.', 'https://rejinkarki77.github.io/atomy-nepal/', 'Atomy Essence Nepal online store home page')],
 about_e='About Nexaflow', about_h='A steady partner for what comes next.',
 about_p='We’re an IT company based in Bhaktapur, Nepal. We help teams decide what to build, then bring the right mix of software, web and AI expertise to make it happen. We start by listening, explain the trade-offs in plain language, and help you choose a next step that fits your goals and budget.',
 about_more='Meet the founders',
 form_e='Get in touch', form_h='Let’s talk about <em>what’s next.</em>', form_p='Tell us what you’re weighing up. You don’t need a finished brief to start the conversation.',
 f=dict(person='Name', person_ph='Your name', reach='Email or phone', reach_ph='you@company.com', service='Service', unsure='Not sure yet', day='Best day for a call', note='What are you working on?', note_ph='A little about your project', send='Send inquiry', trap='Leave this empty'),
 t=dict(needName='Please enter your name.', needReach='Please enter an email or a phone number, so we can reply.', sending='Sending...', ok='Thank you, {name}. Your message has reached us, and we will reply soon.', bad='Your message did not go through. Please email us instead:', subject='Inquiry: {service} | Nexaflow'),
 serv_title='All Services | Software, Web, SaaS & AI | Nexaflow',
 serv_desc='All six Nexaflow services: software development, web development, AI automation, SaaS development, AI e-commerce and AI visibility.',
 serv_e='Nexaflow &nbsp;/&nbsp; Service directory', serv_h1='All <em>services.</em>', serv_e2='01–06 &nbsp;/&nbsp; Capabilities', serv_line='Explore what we build, what we automate, and how we help customers find you.',
 th=('Index', 'Service', 'Scope'), ask='Book',
 serv=dict(
  software=('Software development', 'Build custom products and internal tools around how your business works.', ['Custom applications', 'Integrations', 'Modernization']),
  web=('Web development', 'Create fast, accessible websites that make it easier for customers to take the next step.', ['Marketing sites', 'Web apps', 'Performance']),
  ai=('AI automation', 'Reduce repetitive work by connecting your tools and adding AI where it’s useful.', ['Workflow automation', 'AI assistants', 'Tool integrations']),
  saas=('SaaS development', 'Turn an idea into a usable SaaS product, from the first release to ongoing improvements.', ['Product discovery', 'MVPs', 'Subscription platforms']),
  shop=('AI e-commerce', 'Use AI to improve shopping experiences and simplify how you run your online store.', ['Storefronts', 'Product discovery', 'Store operations']),
  seen=('AI visibility', 'Make your brand easier to find and understand in AI-powered search and answers.', ['Visibility audits', 'Content structure', 'AI search strategy'])),
 flow_e='AI automation', flow_h='How an AI booking <em>flows.</em>', flow_p='From the first message to your confirmed list.',
 flow=['A customer messages you', 'AI replies in their language', 'It takes the order or booking', 'You confirm one clear list', 'A person can step in any time'],
 steps_e='How we work', steps_h='Four steps, no surprises.',
 steps=[('Talk', 'A call about your business and what you need.'), ('Plan', 'You get the scope, the time and the price in writing.'), ('Build', 'You see it as it grows and tell us what to change.'), ('Care', 'We launch it, show you how to use it and stay close.')],
 cta_e='Not sure where to start?', cta_h='Let’s figure it out together.', cta_p='Tell us what you need. We’ll help you narrow down the options.', cta_b='Talk to Nexaflow',
 ab_title='About | Nexaflow, IT Company in Bhaktapur, Nepal', ab_desc='Nexaflow is an IT company in Bhaktapur, Nepal, run by Rejin Karki and Nimesh Pokherel. We guide businesses through software, web and AI decisions.',
 ab_e='About Nexaflow', ab_h1='Two founders. <em>One calm guide.</em>', ab_line='We are Rejin Karki and Nimesh Pokherel. We explain your options in plain words, then build the one you choose.',
 people_e='The team', people_h='You work with the founders.', people=[('Rejin Karki', 'Owner'), ('Nimesh Pokherel', 'Co-founder')],
 vows=[('What we promise', ['Plain words, not technical talk', 'The price in writing before we start', 'An honest no when something will not help you']), ('What we never do', ['Push a service you do not need', 'Promise results we cannot control', 'Share your information with others'])],
)

NE = dict(
 lang='ne', root='/ne/', other='/', other_label='English', other_lang='en', skip='मुख्य सामग्रीमा जानुहोस्', menu='मेनु', nav_label='मुख्य मेनु',
 nav=[('गृहपृष्ठ', ''), ('सेवाहरू', 'services/'), ('हाम्रो काम', '#work'), ('हाम्रो बारेमा', 'about/')], talk='कुरा गरौँ', contact='सम्पर्क',
 place='भक्तपुर, नेपाल', foot='स्वतन्त्र प्रविधि कम्पनी &nbsp;/&nbsp; भक्तपुर, नेपाल', privacy='गोपनीयता',
 for_label='AI अटोमेसन', for_=[('बेकरी', '@/ne/for/bakeries/'), ('क्याफे', '@/ne/for/cafes/'), ('रेस्टुरेन्ट', '@/ne/for/restaurants/'), ('होटल', '@/ne/for/hotels/')],
 home_title='Nexaflow | वेबसाइट र WhatsApp मा AI जवाफ — भक्तपुर, नेपाल',
 home_desc='हामी नेपालका क्याफे, पसल र होटलका लागि वेबसाइट बनाउँछौँ, र WhatsApp, Messenger र Instagram मा ग्राहकलाई तुरुन्त जवाफ दिने AI सहायक पनि। भक्तपुर, नेपाल।',
 eyebrow='Nexaflow मा स्वागत छ &nbsp;/&nbsp; भक्तपुर, नेपाल', h1='कुनै ग्राहक <em>नछुटोस्।</em>',
 line='हामी नेपालका क्याफे, पसल र होटलका लागि वेबसाइट बनाउँछौँ, र WhatsApp, Messenger र Instagram मा ग्राहकलाई तुरुन्त जवाफ दिने AI सहायक पनि।',
 chat=('AI सहायक', 'नमुना कुराकानी', 'आज साँझ ४ जनाको टेबल छ?', 'छ, ७ बजे। बुक गरिदिऊँ?', 'हुन्छ', 'बुक भयो। ७ बजे भेटौँला।'), pause='एनिमेसन रोक्नुहोस्', play='एनिमेसन चलाउनुहोस्',
 explore='सेवाहरू हेर्नुहोस्', talk_us='हामीसँग कुरा गर्नुहोस्', art=('Nexaflow &nbsp;/&nbsp; Field study', 'Fig. 01', 'Systems in flow', '27.67° N &nbsp; 85.43° E'),
 feat_e='हामी के गर्छौँ', feat='मुख्य सेवाहरू।', all='सबै छ सेवा हेर्नुहोस्',
 work_e='हाम्रो काम', work='बनेका र चलिरहेका वेबसाइट।', work_all='हाम्रो काम हेर्नुहोस्', visit='वेबसाइट हेर्नुहोस्',
 works=[('atomy', 'Atomy Essence Nepal', 'अंग्रेजी र नेपालीमा स्किन केयर पसल, WhatsApp मा अर्डरसहित।', 'https://rejinkarki77.github.io/atomy-nepal/', 'Atomy Essence Nepal अनलाइन पसलको गृहपृष्ठ')],
 about_e='Nexaflow को बारेमा', about_h='अबको बाटोमा भरपर्दो साझेदार।',
 about_p='हामी भक्तपुर, नेपालको IT कम्पनी हौँ। के बनाउने भन्ने निर्णयमा सघाउँछौँ, अनि सफ्टवेयर, वेब र AI मिलाएर त्यो काम पूरा गर्छौँ। पहिले तपाईंको कुरा सुन्छौँ, विकल्प सरल भाषामा बुझाउँछौँ, र तपाईंको लक्ष्य र बजेटमा मिल्ने कदम रोज्न साथ दिन्छौँ।',
 about_more='संस्थापकलाई चिन्नुहोस्',
 form_e='सम्पर्क गर्नुहोस्', form_h='अब के गर्ने, <em>कुरा गरौँ।</em>', form_p='तपाईं के सोच्दै हुनुहुन्छ, हामीलाई भन्नुहोस्। कुरा सुरु गर्न पूरा योजना चाहिँदैन।',
 f=dict(person='नाम', person_ph='तपाईंको नाम', reach='इमेल वा फोन', reach_ph='you@company.com', service='सेवा', unsure='अहिले निश्चित छैन', day='कुरा गर्न मिल्ने दिन', note='तपाईं केमा काम गर्दै हुनुहुन्छ?', note_ph='तपाईंको कामबारे छोटो विवरण', send='सन्देश पठाउनुहोस्', trap='यो खाली छोड्नुहोस्'),
 t=dict(needName='कृपया आफ्नो नाम लेख्नुहोस्।', needReach='हामीले जवाफ दिन सकौँ भनेर इमेल वा फोन नम्बर लेख्नुहोस्।', sending='पठाउँदै...', ok='धन्यवाद, {name}। तपाईंको सन्देश हामीले पायौँ। चाँडै जवाफ दिनेछौँ।', bad='सन्देश पठाउन सकिएन। कृपया इमेल गर्नुहोस्:', subject='सोधपुछ: {service} | Nexaflow'),
 serv_title='सबै सेवा | सफ्टवेयर, वेब, SaaS र AI | Nexaflow',
 serv_desc='Nexaflow का छ सेवा: सफ्टवेयर, वेबसाइट, AI अटोमेसन, SaaS, AI ई-कमर्स र AI भिजिबिलिटी।',
 serv_e='Nexaflow &nbsp;/&nbsp; सेवा सूची', serv_h1='हाम्रा <em>सबै सेवा।</em>', serv_e2='०१–०६ &nbsp;/&nbsp; हाम्रो क्षमता', serv_line='हामी के बनाउँछौँ, के स्वचालित गर्छौँ र ग्राहकले तपाईंलाई कसरी भेट्छन्, हेर्नुहोस्।',
 th=('क्रम', 'सेवा', 'काम'), ask='बुक',
 serv=dict(
  software=('सफ्टवेयर निर्माण', 'तपाईंको व्यवसाय चल्ने तरिकाअनुसार बनेका सफ्टवेयर र आन्तरिक साधन।', ['आफ्नै एप', 'साधन जोड्ने काम', 'पुराना प्रणालीको सुधार']),
  web=('वेबसाइट निर्माण', 'ग्राहकलाई अर्को कदम चाल्न सजिलो पार्ने, छिटो र सबैले चलाउन सक्ने वेबसाइट।', ['कम्पनीका वेबसाइट', 'वेब एप', 'गति सुधार']),
  ai=('AI अटोमेसन', 'तपाईंका साधन जोडेर र काम लाग्ने ठाउँमा AI राखेर दोहोरिने काम घटाउँछौँ।', ['कामको अटोमेसन', 'AI सहायक', 'साधन जोड्ने काम']),
  saas=('SaaS निर्माण', 'विचारलाई चलाउन मिल्ने SaaS प्रडक्ट बनाउँछौँ, पहिलो संस्करणदेखि निरन्तर सुधारसम्म।', ['प्रडक्टको योजना', 'पहिलो संस्करण', 'सदस्यता प्लेटफर्म']),
  shop=('AI ई-कमर्स', 'AI को सहयोगले किनमेल राम्रो र अनलाइन पसल चलाउन सजिलो बनाउँछौँ।', ['अनलाइन पसल', 'सामान खोज', 'पसल सञ्चालन']),
  seen=('AI भिजिबिलिटी', 'AI खोज र जवाफमा तपाईंको ब्रान्ड सजिलै भेटिने र बुझिने बनाउँछौँ।', ['भिजिबिलिटी जाँच', 'सामग्रीको संरचना', 'AI खोज रणनीति'])),
 flow_e='AI अटोमेसन', flow_h='AI बुकिङ <em>कसरी चल्छ।</em>', flow_p='पहिलो मेसेजदेखि तपाईंले पक्का गरेको सूचीसम्म।',
 flow=['ग्राहकले मेसेज गर्छन्', 'AI ले उनकै भाषामा जवाफ दिन्छ', 'अर्डर वा बुकिङ लिन्छ', 'तपाईं एउटै सूचीमा पक्का गर्नुहुन्छ', 'जुनसुकै बेला मान्छेले सम्हाल्न सक्छ'],
 steps_e='हामी कसरी काम गर्छौँ', steps_h='चार चरण, सबै स्पष्ट।',
 steps=[('कुराकानी', 'तपाईंको व्यवसाय र आवश्यकताबारे कुरा।'), ('योजना', 'काम, समय र मूल्य लिखित रूपमा पाउनुहुन्छ।'), ('निर्माण', 'बन्दै गर्दा हेर्नुहुन्छ र के बदल्ने भन्नुहुन्छ।'), ('हेरचाह', 'सुरु गर्छौँ, चलाउन सिकाउँछौँ र साथमै रहन्छौँ।')],
 cta_e='कहाँबाट सुरु गर्ने थाहा छैन?', cta_h='सँगै मिलेर रोजौँ।', cta_p='के चाहिएको छ भन्नुहोस्। हामी विकल्प छोट्याउन सघाउँछौँ।', cta_b='Nexaflow सँग कुरा गर्नुहोस्',
 ab_title='हाम्रो बारेमा | Nexaflow, भक्तपुरको IT कम्पनी', ab_desc='Nexaflow भक्तपुर, नेपालको IT कम्पनी हो। Rejin Karki र Nimesh Pokherel ले सफ्टवेयर, वेब र AI का निर्णयमा व्यवसायलाई सघाउँछन्।',
 ab_e='Nexaflow को बारेमा', ab_h1='दुई संस्थापक। <em>एउटै भरोसा।</em>', ab_line='हामी Rejin Karki र Nimesh Pokherel हौँ। हामी सरल भाषामा विकल्प बुझाउँछौँ, अनि तपाईंले रोजेको कुरा बनाउँछौँ।',
 people_e='हाम्रो टोली', people_h='तपाईं सिधै संस्थापकसँग काम गर्नुहुन्छ।', people=[('Rejin Karki', 'मालिक'), ('Nimesh Pokherel', 'सह-संस्थापक')],
 vows=[('हाम्रा वाचा', ['प्राविधिक होइन, सरल भाषा', 'काम सुरु हुनुअघि लिखित मूल्य', 'काम नलाग्ने कुरामा इमानदार “हुँदैन”']), ('हामी कहिल्यै गर्दैनौँ', ['नचाहिने सेवा थोपर्दैनौँ', 'हाम्रो हातमा नभएको नतिजाको वाचा गर्दैनौँ', 'तपाईंको जानकारी अरूलाई दिँदैनौँ'])],
)
