# -*- coding: utf-8 -*-
"""Every word on the site, English and Nepali. Edit here, then run: python site-src/build.py"""

KEYS = ['software', 'web', 'ai', 'saas', 'shop', 'seen']  # order on the services page
FEATURED = KEYS[:3]  # the three on the home page

# Put the real numbers here (digits only, with 977 in front). The WhatsApp and phone cards appear by themselves once they are filled in.
WHATSAPP = ''
PHONE = ''

EN = dict(
 lang='en', root='/', other='/ne/', other_label='नेपाली', other_lang='ne', skip='Skip to content', menu='Toggle navigation menu', nav_label='Main navigation',
 nav=[('Home', ''), ('All Services', 'services/'), ('Work', '@/portfolio/'), ('About Us', 'about/')], book='Book Consultation', cta='Book a Consultation',
 place='Bhaktapur, Nepal', foot='Nexaflow · Bhaktapur, Nepal · Software, Web, SaaS &amp; AI Engineering', privacy='Privacy',
 for_label='AI automation for', for_=[('Bakeries', '@/for/bakeries/'), ('Cafes', '@/for/cafes/'), ('Restaurants', '@/for/restaurants/'), ('Hotels', '@/for/hotels/')],
 home_title='Nexaflow | Software, SaaS & AI Engineering in Bhaktapur, Nepal',
 home_desc='Nexaflow is a Bhaktapur-based software, web, SaaS, and AI engineering studio guiding ambitious teams through high-stakes technology decisions.',
 h1='Calm, expert engineering for <span class="accent">big decisions.</span>', line='Nexaflow builds software, web platforms, SaaS, and AI systems from Bhaktapur, Nepal.',
 feat='Featured services', feat_line='Focused execution across custom software, web platforms, and practical AI automation.', all='View all listings',
 work='Live work', work_line='Two websites we built. Both are online now.', work_all='See the work', visit='Visit the website',
 works=[('wave', 'Wave Fitness', 'A gym in Bhaktapur: coaching, membership plans and opening hours.', 'https://rejinkarki77.github.io/wave-physical-fitness/', 'Wave Fitness website home page'),
        ('atomy', 'Atomy Essence Nepal', 'A skin care store in English and Nepali, with ordering on WhatsApp.', 'https://rejinkarki77.github.io/atomy-nepal/', 'Atomy Essence Nepal online store home page')],
 home_about_h='A quiet partner for consequential builds',
 home_about_p='From Bhaktapur, Nepal, our team guides founders and enterprises through architecture, engineering, and AI integration with calm precision.', about_more='More about us',
 nums=[('6', 'Services'), ('2', 'Languages'), ('2', 'Founders')],
 form_h='Book your consultation', form_p='Speak directly with our engineering team in Bhaktapur for calm, practical guidance on your next build or AI initiative.',
 f=dict(service='Select a service', unsure='All Services (Full-Scope Advisory)', person='Your name', reach='Phone or email', day='Preferred day', time='Preferred time', times=['Any time', 'Morning', 'Afternoon', 'Evening'], note='Brief overview (optional)', send='Send booking', trap='Leave this empty'),
 t=dict(needName='Please enter your name.', needReach='Please enter a phone number or an email, so we can reply.', sending='Sending...', ok='Thank you, {name}. Your booking has reached us, and we will reply to confirm.', bad='Your booking did not go through. Please email us instead:', subject='Service Inquiry: {service} | Nexaflow'),
 ch=dict(whatsapp=('Book via WhatsApp', 'Direct chat with our team'), phone=('Call Directly', ''), email=('Book via Email', '')),
 card_book='Book this service', card_mail='Email Inquiry',
 serv_title='All Services | Software, Web, SaaS & AI | Nexaflow',
 serv_desc='Every Nexaflow service in one place: software development, web development, AI automation, SaaS engineering, AI e-commerce and AI visibility.',
 serv_h1='All current <span class="accent">service listings.</span>', serv_line='Every capability available to book directly with our Bhaktapur engineering team.',
 serv=dict(
  software=('Software Development', 'Custom internal systems, APIs, and enterprise software built for clarity, security, and long-term scale.', ['System architecture & backend APIs', 'Database design & cloud infrastructure', 'Legacy modernization & integrations']),
  web=('Web Development', 'Responsive web platforms and corporate websites engineered for speed, accessibility, and lasting polish.', ['Custom React & modern web applications', 'Interactive 3D & high-precision interfaces', 'Performance optimization & technical SEO']),
  ai=('AI Automation', 'Dependable AI workflows and custom agents that streamline operations and remove repetitive bottlenecks.', ['Document & operations workflow automation', 'Private LLM & knowledge base integration', 'CRM, ERP, and support pipeline routing']),
  saas=('SaaS Engineering', 'Full-cycle subscription software engineered from multi-tenant architecture and billing to global launch.', ['Multi-tenant architecture & auth', 'Subscription billing & analytics', 'Continuous delivery & scaling readiness']),
  shop=('AI E-Commerce Agency', 'Intelligent storefronts combining tailored commerce design with automated merchandising and buyer guidance.', ['Custom storefront architecture & checkout', 'AI-assisted product discovery & support', 'Inventory & order workflow synchronization']),
  seen=('AI Visibility Agency', 'Structured authority and search optimization so your business appears across modern AI answer engines.', ['AI search & citation readiness audits', 'Structured entity & schema architecture', 'Authority content & visibility tracking'])),
 flow_h='How an AI booking works', flow_p='From the first message to your confirmed list.',
 flow=['A customer messages you', 'AI replies in their language', 'It takes the order or booking', 'You confirm one clear list', 'A person can step in any time'],
 steps_h='How we work together',
 steps=[('Talk', 'A call about your business and what you need.'), ('Plan', 'You get the scope, the time and the price in writing.'), ('Build', 'You see it as it grows and tell us what to change.'), ('Care', 'We launch it, show you how to use it and stay close.')],
 ab_title='About Us | Nexaflow, IT Company in Bhaktapur, Nepal', ab_desc='Nexaflow is an IT company in Bhaktapur, Nepal, run by Rejin Karki and Nimesh Pokherel. We guide businesses through software, web and AI decisions.',
 ab_h1='Two founders. <br><span class="accent">One calm guide.</span>', ab_line='We are Rejin Karki and Nimesh Pokherel. We explain your options in plain words, then build the one you choose.',
 people_h='You work with the founders', people=[('Rejin Karki', 'Owner'), ('Nimesh Pokherel', 'Co-founder')],
 vows=[('What we promise', ['Plain words, not technical talk', 'The price in writing before we start', 'An honest no when something will not help you']), ('What we never do', ['Push a service you do not need', 'Promise results we cannot control', 'Share your information with others'])],
)

NE = dict(
 lang='ne', root='/ne/', other='/', other_label='English', other_lang='en', skip='मुख्य सामग्रीमा जानुहोस्', menu='मेनु खोल्नुहोस् वा बन्द गर्नुहोस्', nav_label='मुख्य मेनु',
 nav=[('गृहपृष्ठ', ''), ('सबै सेवा', 'services/'), ('हाम्रो काम', '#work'), ('हाम्रो बारेमा', 'about/')], book='परामर्श बुक गर्नुहोस्', cta='परामर्श बुक गर्नुहोस्',
 place='भक्तपुर, नेपाल', foot='Nexaflow · भक्तपुर, नेपाल · सफ्टवेयर, वेब, SaaS र AI', privacy='गोपनीयता',
 for_label='AI अटोमेसन', for_=[('बेकरी', '@/ne/for/bakeries/'), ('क्याफे', '@/ne/for/cafes/'), ('रेस्टुरेन्ट', '@/ne/for/restaurants/'), ('होटल', '@/ne/for/hotels/')],
 home_title='Nexaflow | भक्तपुरको सफ्टवेयर, SaaS र AI कम्पनी',
 home_desc='Nexaflow भक्तपुर, नेपालको सफ्टवेयर, वेब, SaaS र AI कम्पनी हो। प्रविधिका ठूला निर्णयमा हामी तपाईंको टोलीलाई साथ दिन्छौँ।',
 h1='ठूला निर्णयका लागि <span class="accent">शान्त र दक्ष साथ।</span>', line='Nexaflow भक्तपुर, नेपालबाट सफ्टवेयर, वेब, SaaS र AI प्रणाली बनाउँछ।',
 feat='मुख्य सेवाहरू', feat_line='सफ्टवेयर, वेब र काम लाग्ने AI अटोमेसनमा केन्द्रित काम।', all='सबै सेवा हेर्नुहोस्',
 work='हाम्रो काम', work_line='हामीले बनाएका दुई वेबसाइट। दुवै अहिले अनलाइन छन्।', work_all='हाम्रो काम हेर्नुहोस्', visit='वेबसाइट हेर्नुहोस्',
 works=[('wave', 'Wave Fitness', 'भक्तपुरको जिम: कोचिङ, सदस्यता योजना र खुल्ने समय।', 'https://rejinkarki77.github.io/wave-physical-fitness/', 'Wave Fitness वेबसाइटको गृहपृष्ठ'),
        ('atomy', 'Atomy Essence Nepal', 'अंग्रेजी र नेपालीमा स्किन केयर पसल, WhatsApp मा अर्डरसहित।', 'https://rejinkarki77.github.io/atomy-nepal/', 'Atomy Essence Nepal अनलाइन पसलको गृहपृष्ठ')],
 home_about_h='महत्त्वपूर्ण कामका लागि भरपर्दो साझेदार',
 home_about_p='भक्तपुर, नेपालबाट हाम्रो टोलीले संस्थापक र कम्पनीलाई योजना, निर्माण र AI जोड्ने काममा शान्त र सटीक साथ दिन्छ।', about_more='हाम्रो बारेमा थप',
 nums=[('६', 'सेवा'), ('२', 'भाषा'), ('२', 'संस्थापक')],
 form_h='परामर्श बुक गर्नुहोस्', form_p='तपाईंको नयाँ काम वा AI योजनाबारे भक्तपुरको हाम्रो टोलीसँग सिधै कुरा गर्नुहोस्।',
 f=dict(service='सेवा रोज्नुहोस्', unsure='सबै सेवा (पूर्ण परामर्श)', person='तपाईंको नाम', reach='फोन वा इमेल', day='मिल्ने दिन', time='मिल्ने समय', times=['जुनसुकै समय', 'बिहान', 'दिउँसो', 'साँझ'], note='छोटो विवरण (ऐच्छिक)', send='बुकिङ पठाउनुहोस्', trap='यो खाली छोड्नुहोस्'),
 t=dict(needName='कृपया आफ्नो नाम लेख्नुहोस्।', needReach='हामीले जवाफ दिन सकौँ भनेर फोन नम्बर वा इमेल लेख्नुहोस्।', sending='पठाउँदै...', ok='धन्यवाद, {name}। तपाईंको बुकिङ हामीले पायौँ। पक्का गर्न चाँडै जवाफ दिनेछौँ।', bad='बुकिङ पठाउन सकिएन। कृपया इमेल गर्नुहोस्:', subject='सेवाबारे सोधपुछ: {service} | Nexaflow'),
 ch=dict(whatsapp=('WhatsApp मा बुक गर्नुहोस्', 'हाम्रो टोलीसँग सिधै च्याट'), phone=('फोन गर्नुहोस्', ''), email=('इमेलबाट बुक गर्नुहोस्', '')),
 card_book='यो सेवा बुक गर्नुहोस्', card_mail='इमेल गर्नुहोस्',
 serv_title='सबै सेवा | सफ्टवेयर, वेब, SaaS र AI | Nexaflow',
 serv_desc='Nexaflow का सबै सेवा एकै ठाउँमा: सफ्टवेयर, वेबसाइट, AI अटोमेसन, SaaS, AI ई-कमर्स र AI भिजिबिलिटी।',
 serv_h1='हाम्रा <span class="accent">सबै सेवा।</span>', serv_line='भक्तपुरको हाम्रो टोलीसँग सिधै बुक गर्न मिल्ने हरेक सेवा।',
 serv=dict(
  software=('सफ्टवेयर निर्माण', 'स्पष्ट, सुरक्षित र लामो समय चल्ने गरी बनाइएका आन्तरिक प्रणाली, API र कम्पनीका सफ्टवेयर।', ['प्रणालीको संरचना र ब्याकएन्ड API', 'डाटाबेस र क्लाउडको व्यवस्था', 'पुराना प्रणालीको सुधार र जोड्ने काम']),
  web=('वेबसाइट निर्माण', 'छिटो खुल्ने, सबैले सजिलै चलाउन सक्ने र राम्रो देखिने वेब प्लेटफर्म र कम्पनीका वेबसाइट।', ['React र आधुनिक वेब एप', 'अन्तरक्रियात्मक 3D र सटीक डिजाइन', 'गति सुधार र प्राविधिक SEO']),
  ai=('AI अटोमेसन', 'दोहोरिने काम घटाउने र दैनिक काम सजिलो बनाउने भरपर्दो AI प्रणाली र एजेन्ट।', ['कागजात र दैनिक कामको अटोमेसन', 'आफ्नै LLM र जानकारी भण्डार जोड्ने काम', 'CRM, ERP र ग्राहक सेवाको व्यवस्था']),
  saas=('SaaS निर्माण', 'संरचना र बिलिङदेखि सार्वजनिक सुरुवातसम्म, सदस्यतामा चल्ने सफ्टवेयरको पूरा काम।', ['धेरै ग्राहकका लागि संरचना र लगइन', 'सदस्यता बिलिङ र विश्लेषण', 'निरन्तर अपडेट र विस्तारको तयारी']),
  shop=('AI ई-कमर्स', 'राम्रो पसल डिजाइन, सामानको स्वचालित व्यवस्था र ग्राहकलाई सल्लाह दिने AI भएको अनलाइन पसल।', ['पसलको संरचना र चेकआउट', 'सामान खोज्न र सोध्न AI को सहयोग', 'स्टक र अर्डर मिलाउने काम']),
  seen=('AI भिजिबिलिटी', 'AI ले दिने जवाफमा तपाईंको व्यवसाय भेटियोस् भन्नका लागि जानकारी र खोजको सुधार।', ['AI खोज र उद्धरणको तयारी जाँच', 'व्यवसायको जानकारी र स्किमाको संरचना', 'भरपर्दो सामग्री र भिजिबिलिटीको अनुगमन'])),
 flow_h='AI बुकिङ कसरी चल्छ', flow_p='पहिलो मेसेजदेखि तपाईंले पक्का गरेको सूचीसम्म।',
 flow=['ग्राहकले मेसेज गर्छन्', 'AI ले उनकै भाषामा जवाफ दिन्छ', 'अर्डर वा बुकिङ लिन्छ', 'तपाईं एउटै सूचीमा पक्का गर्नुहुन्छ', 'जुनसुकै बेला मान्छेले सम्हाल्न सक्छ'],
 steps_h='हामी कसरी काम गर्छौँ',
 steps=[('कुराकानी', 'तपाईंको व्यवसाय र आवश्यकताबारे कुरा।'), ('योजना', 'काम, समय र मूल्य लिखित रूपमा पाउनुहुन्छ।'), ('निर्माण', 'बन्दै गर्दा हेर्नुहुन्छ र के बदल्ने भन्नुहुन्छ।'), ('हेरचाह', 'सुरु गर्छौँ, चलाउन सिकाउँछौँ र साथमै रहन्छौँ।')],
 ab_title='हाम्रो बारेमा | Nexaflow, भक्तपुरको IT कम्पनी', ab_desc='Nexaflow भक्तपुर, नेपालको IT कम्पनी हो। Rejin Karki र Nimesh Pokherel ले सफ्टवेयर, वेब र AI का निर्णयमा व्यवसायलाई सघाउँछन्।',
 ab_h1='दुई संस्थापक। <br><span class="accent">एउटै भरोसा।</span>', ab_line='हामी Rejin Karki र Nimesh Pokherel हौँ। हामी सरल भाषामा विकल्प बुझाउँछौँ, अनि तपाईंले रोजेको कुरा बनाउँछौँ।',
 people_h='तपाईं सिधै संस्थापकसँग काम गर्नुहुन्छ', people=[('Rejin Karki', 'मालिक'), ('Nimesh Pokherel', 'सह-संस्थापक')],
 vows=[('हाम्रा वाचा', ['प्राविधिक होइन, सरल भाषा', 'काम सुरु हुनुअघि लिखित मूल्य', 'काम नलाग्ने कुरामा इमानदार “हुँदैन”']), ('हामी कहिल्यै गर्दैनौँ', ['नचाहिने सेवा थोपर्दैनौँ', 'हाम्रो हातमा नभएको नतिजाको वाचा गर्दैनौँ', 'तपाईंको जानकारी अरूलाई दिँदैनौँ'])],
)
