/* HAR-ROG SATHI (MedBot) — Frontend Application */

const I18N = {
  en: {
    brandSub: "MedBot Clinical AI",
    navHome: "Home & About",
    navChat: "AI Symptom Checker",
    navHub: "Disease Hub",
    navInsights: "AI Model Insights",
    emergencyBtn: "Emergency 112 / 108",
    heroBadge: "Self-Hosted Custom ML • English, Hindi & Hinglish",
    handHeroNote: "100% locally trained — caring & private!",
    mascotBubble: "Calm, caring & clear guidance! 💚",
    patientSaidTag: "Patient note:",
    aboutSignature: "— Built for safer primary care literacy across India",
    ctaHandNote: "Ready when you need clarity",
    heroTitle:
      'Trusted First-Step Health Guidance, <span class="sketch-highlight">Built for Every Household<svg class="sketch-underline" viewBox="0 0 320 18" fill="none" preserveAspectRatio="none" aria-hidden="true"><path class="draw-stroke" d="M4 12C68 4 198 3 316 11" stroke="#D97706" stroke-width="4.5" stroke-linecap="round"/><path class="draw-stroke delay" d="M22 16C110 11 225 11 298 15" stroke="#0F5243" stroke-width="2.2" stroke-linecap="round"/></svg></span>',
    heroDesc:
      "Describe your symptoms naturally in English, Hindi, or Hinglish. HAR-ROG SATHI's locally trained clinical ML engine asks smart follow-up questions, screens emergency red flags instantly, and prepares a doctor-ready summary.",
    heroCtaPrimary: "Start Symptom Check →",
    heroCtaSecondary: "Explore Disease Hub",
    heroCtaAbout: "About Us",
    statConditions: "Conditions Modeled",
    statSymptoms: "Clinical Symptoms",
    statLocal: "Self-Trained AI",
    statLatency: "Triage Speed",
    tryBarLabel: "Try instant AI triage:",
    tryPill1: "Fever & Eye Pain",
    tryPill2: "Cough & Cold",
    tryPill3: "Stomach Upset",
    tryPill4: "Red-Flag Demo",
    fpCv: "5-Fold CV Macro-F1: 94.3%",
    fpGuard: "Negation-Aware Red-Flag Guardrail",
    scenDengue: "Dengue Triage",
    scenHindi: "Hindi / Hinglish",
    scenEmergency: "Red-Flag Alert",
    spotKicker: "Preventive Care Spotlight",
    spotTitle: "Common Conditions We Help Screen & Prevent",
    spotSub: "Explore bilingual early warning signs, hygiene checklists, and myth-busting facts curated for Indian primary care.",
    spotDengueTag: "Monsoon Alert",
    spotDengueTitle: "Dengue & Chikungunya",
    spotDengueDesc: "Spot retro-orbital pain, platelet watchouts, and avoid unsafe NSAID self-medication.",
    spotMalariaTag: "Vector-Borne",
    spotMalariaTitle: "Malaria",
    spotMalariaDesc: "Recognize cyclical chills, shivering, and sweating spikes early for rapid blood testing.",
    spotTyphoidTag: "Food & Water",
    spotTyphoidTitle: "Typhoid & GI Care",
    spotTyphoidDesc: "Distinguish sustained water-borne fever from viral stomach flu and protect hydration.",
    spotChronicTag: "Chronic Care",
    spotChronicTitle: "Diabetes & High BP",
    spotChronicDesc: "Identify silent warning signs, lifestyle checklists, and when to schedule screening.",
    spotExplore: "Read prevention guide →",
    ctaBannerTitle: "Ready for Clear, Structured Health Guidance?",
    ctaBannerSub: "Start a private bilingual symptom check or inspect our custom-trained ML benchmarks.",
    ctaBannerBtn: "Launch Symptom Checker →",
    ctaBannerInsights: "View AI Benchmarks",
    previewRunBtn: "Test in Checker →",
    previewTitle: "Live Clinical Triage Preview",
    previewBadge: "Moderate Priority",
    previewQuery: '"Mujhe 3 din se tez bukhar, aankhon ke peeche dard aur jodon mein dard hai."',
    prevSym1: "High Fever",
    prevSym2: "Pain Behind Eyes",
    prevSym3: "Severe Joint Pain",
    prevCond: "Dengue Fever (Suspected)",
    prevSafety:
      "Safety Guardrail: Avoid Ibuprofen/Aspirin (NSAIDs) in suspected Dengue due to bleeding risk. Stay hydrated with ORS & get a CBC/NS1 test.",
    howKicker: "Clinical AI Architecture",
    howTitle: "How HAR-ROG SATHI Works",
    howSub:
      "Powered by custom-trained machine learning models, negation-aware NLP, and information-gain questioning—no black-box API guesswork.",
    step1Title: "Multilingual NLP & Negation",
    step1Desc:
      'Understands English, Hindi & Hinglish with typo recovery while distinguishing active symptoms from negated ones ("no chest pain").',
    step2Title: "Entropy Follow-Up Questions",
    step2Desc:
      "When initial symptoms overlap, an information-gain engine asks the 2 most informative clarifying questions via quick-tap chips.",
    step3Title: "Explainable ML Triage",
    step3Desc:
      "Benchmarked classifiers return Top-3 aligned conditions with confidence bars, exact symptom attribution, and urgency scoring.",
    step4Title: "Red-Flag & OTC Guardrails",
    step4Desc:
      "Immediate emergency alerts for critical symptoms plus condition-specific medication warnings and printable doctor summaries.",
    aboutKicker: "About Us • Our Mission",
    aboutTitle: "Bridging the Primary Care Information Gap",
    aboutP1:
      "Across India, millions of families face a difficult choice when sudden symptoms strike at night or in semi-urban & rural communities: ignore warning signs too long, rely on unverified advice, or self-medicate unsafely.",
    aboutP2:
      'HAR-ROG SATHI ("Every Illness\'s Companion") was built to provide calm, structured, bilingual health literacy—helping people recognize red flags early, prepare clear symptom timelines for physicians, and fight common health myths with evidence-aligned guidance.',
    aboutCommitTitle: "Our Clinical Safety & Accessibility Commitments",
    pillar1:
      "<strong>Educational Guidance, Never Diagnosis:</strong> Transparent confidence scores and mandatory physician-first framing.",
    pillar2:
      "<strong>Voice & Regional Inclusivity:</strong> Built-in Hindi/English voice input and read-aloud support for effortless accessibility.",
    pillar3:
      "<strong>Zero-Prescription Guardrail:</strong> Never prescribes antibiotics or dosages; highlights dangerous OTC pitfalls like NSAIDs in Dengue.",
    pillar4:
      "<strong>Privacy-First Local Storage:</strong> Sessions stay in local SQLite storage with instant one-click history deletion.",
    newChatBtn: "+ New Consultation",
    patientContextTitle: "Patient Context (Optional)",
    ageLabel: "Age Group",
    ageAdult: "Adult (13–59 yrs)",
    ageChild: "Child (0–12 yrs)",
    ageElderly: "Elderly (60+ yrs)",
    pregnantLabel: "Pregnant",
    chronicLabel: "Existing Conditions",
    condDiabetes: "Diabetes",
    condBP: "High BP",
    condAsthma: "Asthma",
    quickPromptsTitle: "Quick Symptom Prompts",
    historyTitle: "Saved Consultations",
    defaultChatTitle: "New Health Consultation",
    chatSub: "Custom ML Triage Engine • Educational Guidance Only",
    summaryBtn: "Doctor Visit Summary",
    sendBtn: "Analyze",
    inputPlaceholder: "Describe your symptoms (e.g., high fever, body ache for 2 days...)",
    hubKicker: "Preventive Public Health",
    hubTitle: "Disease Awareness & Prevention Hub",
    hubSub: "Learn early warning signs, hygiene checklists, and evidence-backed Myths vs. Facts in English & Hindi.",
    hubSearchPlaceholder: "Search diseases, symptoms, prevention...",
    catAll: "All",
    catVector: "Mosquito-Borne",
    catWater: "Water-Borne",
    catResp: "Respiratory",
    catChronic: "Chronic",
    catSkin: "Skin",
    insKicker: "ML Transparency & Benchmarks",
    insTitle: "Custom-Trained AI Model Insights",
    insSub:
      "Live evaluation metrics from our self-hosted training pipeline—strictly split prior to preprocessing with 5-fold cross-validation.",
    footerDisclaimer:
      "<strong>Medical Disclaimer:</strong> HAR-ROG SATHI is an AI-powered educational health awareness system and does <strong>not</strong> provide a medical diagnosis or replace a licensed physician. In emergencies, call <strong>112</strong> or <strong>108</strong> immediately.",
    emModalTitle: "Emergency Helplines (India)",
    emModalDesc:
      "If you or someone nearby has chest pain, difficulty breathing, unconsciousness, severe bleeding, seizures, or sudden one-sided weakness, seek immediate emergency medical care.",
    em112: "National Emergency Response",
    em108: "Ambulance Service",
    em104: "State Health Helpline",
    em14416: "Tele-MANAS Mental Health",
    sumModalTitle: "Doctor Visit Pre-Consultation Summary",
    copySummary: "Copy Summary",
    printSummary: "Print / Save PDF",
    greetingMsg:
      "Namaste! I am HAR-ROG SATHI, your AI health awareness companion. Describe your symptoms in English, Hindi, or Hinglish—or tap a quick prompt on the left. Note: This is educational guidance, not a medical diagnosis.",
  },
  hi: {
    brandSub: "मेडबॉट क्लिनिकल एआई",
    navHome: "होम व परिचय",
    navChat: "लक्षण जांच (AI)",
    navHub: "रोग जागरूकता हब",
    navInsights: "AI मॉडल रिपोर्ट",
    emergencyBtn: "आपातकाल 112 / 108",
    heroBadge: "स्व-प्रशिक्षित कस्टम ML • अंग्रेज़ी, हिंदी व हिंग्लिश",
    handHeroNote: "100% स्व-प्रशिक्षित — सुरक्षित व संवेदनशील!",
    mascotBubble: "शांत, सरल और भरोसेमंद साथ! 💚",
    patientSaidTag: "मरीज़ का नोट:",
    aboutSignature: "— भारत के हर परिवार की सुरक्षित स्वास्थ्य जागरूकता के लिए",
    ctaHandNote: "जब भी आपको सही सलाह की ज़रूरत हो",
    heroTitle:
      'हर घर के लिए भरोसेमंद <span class="sketch-highlight">प्राथमिक स्वास्थ्य मार्गदर्शन<svg class="sketch-underline" viewBox="0 0 320 18" fill="none" preserveAspectRatio="none" aria-hidden="true"><path class="draw-stroke" d="M4 12C68 4 198 3 316 11" stroke="#D97706" stroke-width="4.5" stroke-linecap="round"/><path class="draw-stroke delay" d="M22 16C110 11 225 11 298 15" stroke="#0F5243" stroke-width="2.2" stroke-linecap="round"/></svg></span>',
    heroDesc:
      "अपने लक्षण हिंदी, अंग्रेज़ी या हिंग्लिश में लिखें या बोलकर बताएं। HAR-ROG SATHI का स्व-प्रशिक्षित AI सही फॉलो-अप सवाल पूछता है, गंभीर खतरों की तुरंत पहचान करता है और डॉक्टर के लिए सारांश तैयार करता है।",
    heroCtaPrimary: "लक्षण जांच शुरू करें →",
    heroCtaSecondary: "रोग जागरूकता हब देखें",
    heroCtaAbout: "हमारे बारे में",
    statConditions: "प्रमुख रोग पैटर्न",
    statSymptoms: "क्लिनिकल लक्षण",
    statLocal: "स्व-प्रशिक्षित AI",
    statLatency: "तुरंत आकलन",
    tryBarLabel: "तुरंत AI जांच आज़माएं:",
    tryPill1: "तेज बुखार व आंख दर्द",
    tryPill2: "खांसी व जुकाम",
    tryPill3: "पेट दर्द व उल्टी",
    tryPill4: "आपातकालीन डेमो",
    fpCv: "5-Fold CV Macro-F1: 94.3%",
    fpGuard: "निगेशन-सचेत रेड-फ्लैग सुरक्षा",
    scenDengue: "डेंगू ट्राइएज",
    scenHindi: "हिंदी / हिंग्लिश",
    scenEmergency: "रेड-फ्लैग अलर्ट",
    spotKicker: "निवारक स्वास्थ्य झलक",
    spotTitle: "प्रमुख रोग जिनकी पहचान और बचाव में हम मदद करते हैं",
    spotSub: "भारतीय प्राथमिक स्वास्थ्य देखभाल के लिए शुरुआती चेतावनी संकेत, स्वच्छता नियम और मिथक बनाम तथ्य जानें।",
    spotDengueTag: "मानसून अलर्ट",
    spotDengueTitle: "डेंगू और चिकनगुनिया",
    spotDengueDesc: "आंखों के पीछे दर्द व प्लेटलेट्स की निगरानी समझें और असुरक्षित NSAID दवाओं से बचें।",
    spotMalariaTag: "मच्छर जनित",
    spotMalariaTitle: "मलेरिया",
    spotMalariaDesc: "कंपकंपी, ठंड व पसीने वाले बुखार की समय पर पहचान कर रक्त जांच कराएं।",
    spotTyphoidTag: "भोजन व जल",
    spotTyphoidTitle: "टाइफाइड और पेट रोग",
    spotTyphoidDesc: "दूषित पानी से होने वाले बुखार और पेट संक्रमण में अंतर जानें व ORS से बचाव करें।",
    spotChronicTag: "दीर्घकालिक रोग",
    spotChronicTitle: "डायबिटीज और हाई बीपी",
    spotChronicDesc: "खामोश चेतावनी संकेतों की पहचान करें और नियमित जांच की समय-सारणी जानें।",
    spotExplore: "बचाव गाइड पढ़ें →",
    ctaBannerTitle: "क्या आप स्पष्ट स्वास्थ्य मार्गदर्शन के लिए तैयार हैं?",
    ctaBannerSub: "गोपनीय द्विभाषी लक्षण जांच शुरू करें या हमारे कस्टम ML बेंचमार्क देखें।",
    ctaBannerBtn: "लक्षण जांच शुरू करें →",
    ctaBannerInsights: "AI बेंचमार्क देखें",
    previewRunBtn: "चेकर में जांचें →",
    previewTitle: "लाइव क्लिनिकल ट्राइएज झलक",
    previewBadge: "मध्यम प्राथमिकता",
    previewQuery: '"मुझे 3 दिन से तेज बुखार, आंखों के पीछे दर्द और जोड़ों में दर्द है।"',
    prevSym1: "तेज बुखार",
    prevSym2: "आंखों के पीछे दर्द",
    prevSym3: "जोड़ों में तेज दर्द",
    prevCond: "डेंगू बुखार (संभावित)",
    prevSafety:
      "सुरक्षा चेतावनी: संदिग्ध डेंगू में इबुप्रोफेन/एस्पिरिन (NSAIDs) न लें—रक्तस्राव का खतरा हो सकता है। ORS पिएं और डॉक्टर से CBC/NS1 जांच कराएं।",
    howKicker: "क्लिनिकल AI कार्यप्रणाली",
    howTitle: "HAR-ROG SATHI कैसे काम करता है",
    howSub:
      "कस्टम-ट्रेन्ड मशीन लर्निंग मॉडल, निगेशन-सचेत NLP और स्मार्ट फॉलो-अप प्रश्नों पर आधारित—बिना किसी बाहरी API के।",
    step1Title: "बहुभाषी NLP और निगेशन",
    step1Desc:
      'हिंदी, अंग्रेज़ी व हिंग्लिश समझता है और सक्रिय लक्षणों को नकारे गए लक्षणों ("सीने में दर्द नहीं") से अलग पहचानता है।',
    step2Title: "स्मार्ट फॉलो-अप प्रश्न",
    step2Desc:
      "जब शुरुआती लक्षण कई रोगों से मेल खाते हैं, तो एंट्रॉपी इंजन 2 सबसे सटीक स्पष्टीकरण सवाल पूछता है।",
    step3Title: "पारदर्शी ML ट्राइएज",
    step3Desc:
      "बेंचमार्क मॉडल संभावित 3 स्थितियां, कॉन्फिडेंस बार, लक्षण-आधारित कारण और प्राथमिकता स्तर दिखाते हैं।",
    step4Title: "आपातकालीन व दवा सुरक्षा",
    step4Desc:
      "गंभीर लक्षणों पर तुरंत 112/108 अलर्ट, दवा सावधानियां और डॉक्टर को दिखाने हेतु प्रिंटेबल सारांश।",
    aboutKicker: "हमारे बारे में • हमारा उद्देश्य",
    aboutTitle: "प्राथमिक स्वास्थ्य जागरूकता की खाई को पाटना",
    aboutP1:
      "भारत के लाखों परिवारों को रात के समय या ग्रामीण/अर्ध-शहरी क्षेत्रों में लक्षण उभरने पर सही जानकारी नहीं मिल पाती—जिससे या तो देर होती है या बिना सलाह दवा ले ली जाती है।",
    aboutP2:
      "HAR-ROG SATHI ('हर रोग साथी') सरल, द्विभाषी और सुरक्षित स्वास्थ्य मार्गदर्शन प्रदान करता है ताकि लोग शुरुआती खतरे के संकेत पहचान सकें और डॉक्टर के पास सही विवरण के साथ पहुंचें।",
    aboutCommitTitle: "हमारी सुरक्षा और सुलभता प्रतिबद्धताएं",
    pillar1:
      "<strong>केवल शैक्षिक मार्गदर्शन, निदान नहीं:</strong> स्पष्ट कॉन्फिडेंस स्कोर और डॉक्टर से परामर्श की प्राथमिकता।",
    pillar2:
      "<strong>आवाज़ और क्षेत्रीय भाषा समर्थन:</strong> हिंदी/अंग्रेज़ी वॉयस इनपुट और बोलकर सुनने की सुविधा।",
    pillar3:
      "<strong>दवा सुरक्षा नियम:</strong> कोई एंटीबायोटिक या खुराक नहीं बताता; डेंगू में NSAID जैसी खतरनाक गलतियों से बचाता है।",
    pillar4:
      "<strong>गोपनीयता-प्रथम स्थानीय डेटा:</strong> चैट डेटा स्थानीय SQLite में सुरक्षित रहता है जिसे कभी भी हटाया जा सकता है।",
    newChatBtn: "+ नया परामर्श",
    patientContextTitle: "रोगी विवरण (वैकल्पिक)",
    ageLabel: "आयु वर्ग",
    ageAdult: "वयस्क (13–59 वर्ष)",
    ageChild: "बच्चा (0–12 वर्ष)",
    ageElderly: "बुजुर्ग (60+ वर्ष)",
    pregnantLabel: "गर्भावस्था",
    chronicLabel: "मौजूदा बीमारियां",
    condDiabetes: "डायबिटीज",
    condBP: "हाई बीपी",
    condAsthma: "अस्थमा",
    quickPromptsTitle: "त्वरित लक्षण उदाहरण",
    historyTitle: "पिछले परामर्श",
    defaultChatTitle: "नया स्वास्थ्य परामर्श",
    chatSub: "कस्टम ML ट्राइएज इंजन • केवल शैक्षिक मार्गदर्शन",
    summaryBtn: "डॉक्टर विज़िट सारांश",
    sendBtn: "जांचें",
    inputPlaceholder: "अपने लक्षण लिखें (जैसे: 2 दिन से तेज बुखार और सिरदर्द है...)",
    hubKicker: "निवारक जन स्वास्थ्य",
    hubTitle: "रोग जागरूकता एवं रोकथाम हब",
    hubSub: "शुरुआती चेतावनी संकेत, स्वच्छता नियम और मिथक बनाम तथ्य हिंदी व अंग्रेज़ी में जानें।",
    hubSearchPlaceholder: "बीमारी, लक्षण या बचाव खोजें...",
    catAll: "सभी",
    catVector: "मच्छर जनित",
    catWater: "जल जनित",
    catResp: "श्वसन तंत्र",
    catChronic: "दीर्घकालिक",
    catSkin: "त्वचा रोग",
    insKicker: "ML पारदर्शिता और बेंचमार्क",
    insTitle: "स्व-प्रशिक्षित AI मॉडल रिपोर्ट",
    insSub: "हमारे स्थानीय प्रशिक्षण पाइपलाइन के लाइव मूल्यांकन आंकड़े—डेटा लीकेज से मुक्त और 5-फोल्ड क्रॉस-वैलिडेशन पर आधारित।",
    footerDisclaimer:
      "<strong>चिकित्सा अस्वीकरण:</strong> HAR-ROG SATHI एक AI आधारित शैक्षिक स्वास्थ्य जागरूकता प्रणाली है और यह किसी योग्य डॉक्टर के निदान का विकल्प <strong>नहीं</strong> है। आपात स्थिति में तुरंत <strong>112</strong> या <strong>108</strong> पर कॉल करें।",
    emModalTitle: "आपातकालीन हेल्पलाइन (भारत)",
    emModalDesc:
      "यदि सीने में दर्द, सांस लेने में कठिनाई, बेहोशी, गंभीर रक्तस्राव, दौरे या अचानक शरीर के एक हिस्से में कमजोरी हो, तो तुरंत आपातकालीन चिकित्सा सहायता लें।",
    em112: "राष्ट्रीय आपातकालीन सेवा",
    em108: "एम्बुलेंस सेवा",
    em104: "राज्य स्वास्थ्य हेल्पलाइन",
    em14416: "Tele-MANAS मानसिक स्वास्थ्य",
    sumModalTitle: "डॉक्टर परामर्श पूर्व सारांश",
    copySummary: "सारांश कॉपी करें",
    printSummary: "प्रिंट / PDF सहेजें",
    greetingMsg:
      "नमस्ते! मैं HAR-ROG SATHI हूँ—आपका AI स्वास्थ्य जागरूकता साथी। आप अपने लक्षण हिंदी, अंग्रेज़ी या हिंग्लिश में लिख सकते हैं या बाईं ओर से उदाहरण चुन सकते हैं। नोट: यह केवल शैक्षिक मार्गदर्शन है, चिकित्सकीय निदान नहीं।",
  },
};

const QUICK_PROMPTS = {
  en: [
    { label: "Fever, Eye Pain & Joint Ache", msg: "I have had high fever, pain behind eyes and severe joint pain for 3 days" },
    { label: "Chills, Shivering & Sweating", msg: "High fever with chills and shivering and sweating since 2 days" },
    { label: "Dry Cough & Sore Throat", msg: "I have dry cough, sore throat and runny nose for 2 days" },
    { label: "Stomach Pain & Loose Motions", msg: "Stomach pain, vomiting and loose motions since morning" },
    { label: "Burning During Urination", msg: "I have burning urination and frequent urination for 2 days" },
    { label: "Ring-Shaped Itchy Rash", msg: "I have a ring shaped patch with severe itching on my skin" },
  ],
  hi: [
    { label: "तेज बुखार, आंखों व जोड़ों में दर्द", msg: "मुझे 3 दिन से तेज बुखार, आंखों के पीछे दर्द और जोड़ों में दर्द है" },
    { label: "ठंड लगकर बुखार व पसीना", msg: "मुझे 2 दिन से ठंड लगना, तेज बुखार और पसीना आ रहा है" },
    { label: "सूखी खांसी व गले में खराश", msg: "मुझे 2 दिन से सूखी खांसी, गले में खराश और नाक बह रही है" },
    { label: "पेट दर्द, उल्टी व दस्त", msg: "सुबह से पेट में दर्द, उल्टी और दस्त हो रहे हैं" },
    { label: "पेशाब में जलन", msg: "मुझे 2 दिन से पेशाब में जलन और बार-बार पेशाब आ रहा है" },
    { label: "गोल खुजलीदार दाद", msg: "त्वचा पर गोल खुजलीदार दाद और तेज खुजली है" },
  ],
};

const state = {
  lang: localStorage.getItem("hrs_lang") || "en",
  view: "home",
  sessionId: localStorage.getItem("hrs_session_id") || generateSessionId(),
  diseases: [],
  hubCategory: "all",
  hubSearch: "",
  chronicConditions: new Set(),
  recognition: null,
  isListening: false,
  latestSummaryText: "",
};

function generateSessionId() {
  return "hrs-" + Math.random().toString(36).substring(2, 10);
}

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function applyTranslations() {
  document.documentElement.lang = state.lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (key) el.textContent = t(key);
  });
  document.querySelectorAll("[data-i18n-html]").forEach((el) => {
    const key = el.getAttribute("data-i18n-html");
    if (key) el.innerHTML = t(key);
  });
  document.getElementById("chatInput").placeholder = t("inputPlaceholder");
  document.getElementById("hubSearch").placeholder = t("hubSearchPlaceholder");

  document.querySelectorAll(".lang-opt").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === state.lang);
  });

  renderQuickPrompts();
  renderHeroPreviewScenario(state.previewScenario || "dengue");
  renderSpotlightGrid();
  if (state.view === "hub") renderDiseaseHub();
  if (state.view === "insights") loadModelInsights();
}

const PREVIEW_QUERIES = {
  dengue: {
    en: "Mujhe 3 din se tez bukhar, aankhon ke peeche dard aur jodon mein dard hai.",
    hi: "मुझे 3 दिन से तेज बुखार, आंखों के पीछे दर्द और जोड़ों में दर्द है।",
  },
  hindi: {
    en: "2 din se sukhi khansi, naak behna aur gale mein kharash hai, seene mein dard nahi hai.",
    hi: "2 दिन से सूखी खांसी, नाक बहना और गले में खराश है, सीने में दर्द नहीं है।",
  },
  emergency: {
    en: "Sudden severe chest pain and difficulty breathing since 20 minutes.",
    hi: "अचानक सीने में तेज दर्द और सांस लेने में बहुत तकलीफ हो रही है।",
  },
};

async function renderHeroPreviewScenario(key) {
  state.previewScenario = key;
  const query = (PREVIEW_QUERIES[key] || PREVIEW_QUERIES.dengue)[state.lang];
  const stage = document.getElementById("previewDynamicWrap");
  if (!stage || !query) return;

  document.querySelectorAll(".preview-tab").forEach((tab) => {
    tab.classList.toggle("active", tab.dataset.scenario === key);
  });

  stage.classList.add("switching");
  try {
    const res = await fetch("/api/preview", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: query, language: state.lang }),
    });
    const data = await res.json();
    const hi = state.lang === "hi";
    const lvl = data.triage_level || "low";
    const badgeLabels = hi
      ? {
          low: data.triage_level ? "कम - घरेलू देखभाल" : "स्मार्ट फॉलो-अप",
          moderate: "मध्यम प्राथमिकता",
          high: "उच्च - तुरंत चिकित्सा",
        }
      : {
          low: data.triage_level ? "Low - Self-Care" : "Clarifying Triage",
          moderate: "Moderate Priority",
          high: "High - Immediate Care",
        };

    const badge = document.getElementById("previewBadgeEl");
    badge.className = `rubber-stamp triage-${lvl}`;
    badge.textContent = badgeLabels[lvl] || lvl;

    document.getElementById("previewQueryEl").textContent = `"${query}"`;
    const chipsHtml = [
      ...(data.extracted_symptoms || []).map(
        (s) => `<span class="sym-chip ${s.is_red_flag ? "red" : ""}">${escapeHtml(s.label)}</span>`
      ),
      ...(data.negated_symptoms || []).map(
        (s) => `<span class="sym-chip negated">${hi ? "नहीं:" : "No"} ${escapeHtml(s.label)}</span>`
      ),
    ].join("");
    document.getElementById("previewChipsEl").innerHTML = chipsHtml;

    const topCond = (data.possible_conditions || [])[0];
    const bar = document.getElementById("previewBarEl");
    if (data.red_flag) {
      document.getElementById("previewCondEl").textContent = hi
        ? "तुरंत आपातकालीन चेतावनी सक्रिय"
        : "Immediate Emergency Screening Triggered";
      document.getElementById("previewConfEl").textContent = "RED FLAG";
      bar.style.width = "100%";
      bar.style.background = "#DC2626";
    } else if (topCond) {
      document.getElementById("previewCondEl").textContent = topCond.name;
      document.getElementById("previewConfEl").textContent = `${topCond.confidence}%`;
      bar.style.width = `${Math.min(100, topCond.confidence)}%`;
      bar.style.background = "";
    } else {
      const fq = (data.follow_up_questions || [])[0];
      document.getElementById("previewCondEl").textContent = fq
        ? fq.question
        : hi
        ? "अधिक स्पष्टता के लिए फॉलो-अप प्रश्न"
        : "Awaiting follow-up clarification";
      document.getElementById("previewConfEl").textContent = hi ? "फॉलो-अप" : "STEP 2";
      bar.style.width = "45%";
      bar.style.background = "#D97706";
    }

    document.getElementById("previewSafetyEl").textContent = data.otc_safety_note || data.reply;
    document.getElementById("previewLatencyEl").textContent = `${
      hi ? "लाइव ML समय:" : "Live ML Inference:"
    } ${data.inference_ms} ms`;
  } catch (err) {
    console.error("Preview fetch failed:", err);
  } finally {
    stage.classList.remove("switching");
  }
}

async function initDynamicPlatform() {
  try {
    const [healthRes, insightsRes, diseasesRes] = await Promise.all([
      fetch("/api/health"),
      fetch("/api/model-insights"),
      fetch("/api/diseases"),
    ]);
    const health = await healthRes.json();
    const insights = await insightsRes.json();
    const diseases = await diseasesRes.json();

    state.diseases = diseases;
    state.modelInsights = insights;

    const disEl = document.getElementById("heroStatDiseases");
    const symEl = document.getElementById("heroStatSymptoms");
    if (disEl && health.num_diseases) {
      disEl.dataset.target = String(health.num_diseases);
      disEl.dataset.suffix = "";
      disEl.textContent = String(health.num_diseases);
    }
    if (symEl && health.num_symptoms) {
      symEl.dataset.target = String(health.num_symptoms);
      symEl.dataset.suffix = "+";
      symEl.textContent = `${health.num_symptoms}+`;
    }

    const bestBench = insights?.symptom_classifier?.benchmarks?.[0];
    const fpCv = document.getElementById("fpCvBadge");
    if (fpCv && bestBench) {
      const f1Pct = (bestBench.cv_macro_f1_mean * 100).toFixed(1);
      fpCv.textContent = `5-Fold CV Macro-F1: ${f1Pct}%`;
    }

    renderSpotlightGrid();
  } catch (err) {
    console.error("Dynamic platform init error:", err);
  }
}

function renderSpotlightGrid() {
  const grid = document.getElementById("spotlightGrid");
  if (!grid || !state.diseases.length) return;
  const hi = state.lang === "hi";
  const themes = ["card-warm", "card-sage", "card-sky", "card-blush"];
  const spotlightIds = ["dengue", "malaria", "typhoid", "diabetes"];
  const picked = spotlightIds
    .map((id) => state.diseases.find((d) => d.id === id))
    .filter(Boolean);
  const items = picked.length ? picked : state.diseases.slice(0, 4);

  grid.innerHTML = items
    .map((d, idx) => {
      const tag = hi ? d.tag_hi : d.tag_en;
      const title = hi ? d.title_hi : d.title_en;
      const desc = hi ? d.overview_hi : d.overview_en;
      const linkText = t("spotExplore");
      return `
        <div class="spotlight-card ${themes[idx % themes.length]} reveal visible delay-${idx + 1}" data-spot="${escapeHtml(d.id)}">
          <div class="spot-tag">${escapeHtml(tag)}</div>
          <h3>${escapeHtml(title)}</h3>
          <p>${escapeHtml(desc)}</p>
          <span class="spot-link">${escapeHtml(linkText)}</span>
        </div>`;
    })
    .join("");

  grid.querySelectorAll(".spotlight-card").forEach((card) => {
    card.addEventListener("click", () => {
      const targetId = card.dataset.spot;
      state.hubSearch = "";
      state.hubCategory = "all";
      document.getElementById("hubSearch").value = "";
      document.querySelectorAll(".filter-pill").forEach((p) => p.classList.toggle("active", p.dataset.cat === "all"));
      switchView("hub");
      setTimeout(() => {
        const el = document.getElementById(`disease-card-${targetId}`);
        if (el) el.scrollIntoView({ behavior: "smooth", block: "center" });
      }, 180);
    });
  });
}

function initLandingAnimations() {
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("visible"));
  }

  document.querySelectorAll(".count-up").forEach((el) => {
    const target = Number(el.dataset.target || 0);
    const suffix = el.dataset.suffix || "";
    const duration = 900;
    const start = performance.now();
    function tick(now) {
      const p = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = `${Math.round(target * eased)}${suffix}`;
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  });
}

function switchView(viewName) {
  state.view = viewName;
  ["home", "chat", "hub", "insights"].forEach((v) => {
    document.getElementById(`view-${v}`).classList.toggle("hidden", v !== viewName);
  });
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.nav === viewName);
  });
  window.scrollTo({ top: 0, behavior: "smooth" });

  if (viewName === "chat") {
    loadSessions();
    loadHistory(state.sessionId);
  } else if (viewName === "hub") {
    loadDiseases();
  } else if (viewName === "insights") {
    loadModelInsights();
  }
}

function getPatientContext() {
  return {
    age_group: document.getElementById("ctxAge").value,
    sex: "unspecified",
    pregnant: document.getElementById("ctxPregnant").checked,
    chronic_conditions: Array.from(state.chronicConditions),
  };
}

function renderQuickPrompts() {
  const wrap = document.getElementById("quickPromptsList");
  const list = QUICK_PROMPTS[state.lang] || QUICK_PROMPTS.en;
  wrap.innerHTML = list
    .map(
      (p) =>
        `<button type="button" class="quick-prompt-btn" data-prompt="${escapeHtml(p.msg)}">${escapeHtml(p.label)}</button>`
    )
    .join("");
  wrap.querySelectorAll(".quick-prompt-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      sendChatMessage({ message: btn.dataset.prompt });
    });
  });
}

async function loadSessions() {
  try {
    const res = await fetch("/api/sessions");
    const sessions = await res.json();
    const listEl = document.getElementById("sessionList");
    if (!sessions.length) {
      listEl.innerHTML = `<div style="font-size:0.8rem;color:var(--slate-500)">${
        state.lang === "hi" ? "कोई सहेजा गया परामर्श नहीं" : "No saved consultations yet"
      }</div>`;
      return;
    }
    listEl.innerHTML = sessions
      .map(
        (s) => `
        <div class="session-item ${s.id === state.sessionId ? "active" : ""}" data-sid="${escapeHtml(s.id)}">
          <span class="session-name">${escapeHtml(s.title)}</span>
          <button type="button" class="session-del" data-del="${escapeHtml(s.id)}" title="Delete">✕</button>
        </div>`
      )
      .join("");

    listEl.querySelectorAll(".session-item").forEach((item) => {
      item.addEventListener("click", (e) => {
        if (e.target.closest(".session-del")) return;
        state.sessionId = item.dataset.sid;
        localStorage.setItem("hrs_session_id", state.sessionId);
        loadSessions();
        loadHistory(state.sessionId);
      });
    });

    listEl.querySelectorAll(".session-del").forEach((delBtn) => {
      delBtn.addEventListener("click", async (e) => {
        e.stopPropagation();
        const sid = delBtn.dataset.del;
        await fetch(`/api/history/${encodeURIComponent(sid)}`, { method: "DELETE" });
        if (sid === state.sessionId) {
          startNewChat();
        } else {
          loadSessions();
        }
      });
    });
  } catch (err) {
    console.error("Failed to load sessions:", err);
  }
}

function applyPatientContextToUI(ctx) {
  if (!ctx) return;
  const ageEl = document.getElementById("ctxAge");
  const pregEl = document.getElementById("ctxPregnant");
  if (ageEl && ctx.age_group) ageEl.value = ctx.age_group;
  if (pregEl) pregEl.checked = Boolean(ctx.pregnant);
  state.chronicConditions = new Set(ctx.chronic_conditions || []);
  document.querySelectorAll(".chronic-pill").forEach((pill) => {
    pill.classList.toggle("active", state.chronicConditions.has(pill.dataset.cond));
  });
}

async function persistPatientContext() {
  try {
    await fetch(`/api/sessions/${encodeURIComponent(state.sessionId)}/context`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(getPatientContext()),
    });
  } catch (err) {
    console.error("Failed to persist patient context:", err);
  }
}

function updateActiveSessionBar(sessionState) {
  const bar = document.getElementById("activeSessionBar");
  if (!bar) return;
  const confirmed = sessionState?.confirmed_symptoms || [];
  const negated = sessionState?.negated_symptoms || [];
  if (!confirmed.length && !negated.length) {
    bar.classList.add("hidden");
    return;
  }
  const hi = state.lang === "hi";
  const durLabels = hi
    ? { "1_day": "1 दिन", "2_3_days": "2–3 दिन", "4_7_days": "4–7 दिन", gt_7_days: "1+ सप्ताह" }
    : { "1_day": "1 day", "2_3_days": "2–3 days", "4_7_days": "4–7 days", gt_7_days: "> 1 week" };
  const dur = durLabels[sessionState?.duration_bucket || "2_3_days"] || "2–3 days";
  bar.classList.remove("hidden");
  bar.innerHTML = `
    <span>${hi ? `सक्रिय लक्षण: ${confirmed.length} | नकारे गए: ${negated.length}` : `Tracked Symptoms: ${confirmed.length} active | ${negated.length} ruled out`}</span>
    <span>${hi ? `अवधि: ${dur}` : `Duration: ${dur}`}</span>
  `;
}

async function loadHistory(sessionId) {
  const container = document.getElementById("chatMessages");
  container.innerHTML = "";
  try {
    const res = await fetch(`/api/history/${encodeURIComponent(sessionId)}`);
    const data = await res.json();
    document.getElementById("chatSessionTitle").textContent = data.title || t("defaultChatTitle");
    applyPatientContextToUI(data.patient_context);
    updateActiveSessionBar(data.state);

    if (!data.messages || data.messages.length === 0) {
      appendGreetingCard();
      return;
    }

    data.messages.forEach((m) => {
      if (m.role === "user") {
        appendUserBubble(m.content);
      } else if (m.structured) {
        appendAssistantCard(m.structured);
      } else {
        appendAssistantCard({ response_type: "greeting", reply: m.content });
      }
    });
    container.scrollTop = container.scrollHeight;
  } catch (err) {
    console.error("Failed to load history:", err);
    appendGreetingCard();
  }
}

function appendGreetingCard() {
  const container = document.getElementById("chatMessages");
  const starter =
    state.lang === "hi"
      ? [
          { label: "तेज बुखार व सिरदर्द", msg: "मुझे 2 दिन से तेज बुखार और सिरदर्द है" },
          { label: "खांसी व गले में खराश", msg: "मुझे सूखी खांसी और गले में खराश है" },
          { label: "पेट दर्द व उल्टी", msg: "मुझे पेट में दर्द और उल्टी हो रही है" },
        ]
      : [
          { label: "Fever & Headache", msg: "I have had high fever and headache for 2 days" },
          { label: "Cough & Cold", msg: "I have dry cough, sore throat and runny nose" },
          { label: "Stomach Pain", msg: "I have stomach pain, nausea and loose motions" },
        ];
  appendAssistantCard({
    response_type: "clarification",
    reply: t("greetingMsg"),
    follow_up_questions: [
      {
        question: state.lang === "hi" ? "शुरू करने के लिए चुनें या नीचे टाइप करें:" : "Tap a starter or type below:",
        quick_replies: starter.map((s) => ({ label: s.label, message: s.msg })),
      },
    ],
  });
}

function appendUserBubble(text) {
  const container = document.getElementById("chatMessages");
  const row = document.createElement("div");
  row.className = "msg-row user";
  row.innerHTML = `<div class="bubble-user">${escapeHtml(text)}</div>`;
  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
}

function appendTypingIndicator() {
  const container = document.getElementById("chatMessages");
  const row = document.createElement("div");
  row.className = "msg-row assistant";
  row.id = "typingIndicator";
  row.innerHTML = `<div class="bot-card"><div class="typing-dots"><span></span><span></span><span></span></div></div>`;
  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
}

function removeTypingIndicator() {
  const el = document.getElementById("typingIndicator");
  if (el) el.remove();
}

function speakText(text) {
  if (!("speechSynthesis" in window)) return;
  window.speechSynthesis.cancel();
  const clean = text.replace(/\*\*/g, "");
  const utter = new SpeechSynthesisUtterance(clean);
  utter.lang = state.lang === "hi" ? "hi-IN" : "en-IN";
  utter.rate = 0.98;
  window.speechSynthesis.speak(utter);
}

function formatSimpleBold(text) {
  return escapeHtml(text).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
}

function appendAssistantCard(data) {
  const container = document.getElementById("chatMessages");
  const row = document.createElement("div");
  row.className = "msg-row assistant";

  const isEmergency = data.response_type === "emergency" || data.red_flag;
  let triageBadgeHtml = "";
  if (data.triage_level) {
    const labels =
      state.lang === "hi"
        ? { low: "कम - घरेलू देखभाल", moderate: "मध्यम - डॉक्टर से मिलें", high: "उच्च - तुरंत चिकित्सा जांच" }
        : { low: "Low - Self-Care", moderate: "Moderate - Consult Doctor Soon", high: "High - Seek Immediate Care" };
    triageBadgeHtml = `<span class="triage-badge triage-${data.triage_level}">${escapeHtml(
      labels[data.triage_level] || data.triage_level
    )}</span>`;
  }

  let chipsHtml = "";
  if ((data.extracted_symptoms && data.extracted_symptoms.length) || (data.negated_symptoms && data.negated_symptoms.length)) {
    const active = (data.extracted_symptoms || [])
      .map((s) => `<span class="sym-chip ${s.is_red_flag ? "red" : ""}">${escapeHtml(s.label)}</span>`)
      .join("");
    const neg = (data.negated_symptoms || [])
      .map((s) => `<span class="sym-chip negated">${state.lang === "hi" ? "नहीं:" : "No"} ${escapeHtml(s.label)}</span>`)
      .join("");
    chipsHtml = `<div class="chip-row">${active}${neg}</div>`;
  }

  let conditionsHtml = "";
  if (data.possible_conditions && data.possible_conditions.length) {
    const condTitle = state.lang === "hi" ? "संभावित स्वास्थ्य स्थितियां (केवल जागरूकता):" : "Aligned Health Patterns (Educational):";
    const items = data.possible_conditions
      .map((c) => {
        const attr =
          c.attribution && c.attribution.length
            ? `<div class="cond-meta"><strong>${state.lang === "hi" ? "मेल खाने वाले लक्षण:" : "Matched:"}</strong> ${escapeHtml(
                c.attribution.join(", ")
              )}</div>`
            : "";
        const hubBtn = c.hub_id
          ? `<button type="button" class="hub-link-btn" data-hub="${escapeHtml(c.hub_id)}">${
              state.lang === "hi" ? "रोग हब में चेतावनी व बचाव देखें →" : "View warning signs & prevention in Hub →"
            }</button>`
          : "";
        return `
          <div class="condition-item">
            <div class="cond-top">
              <span class="cond-name">${escapeHtml(c.name)}</span>
              <span class="cond-conf">${c.confidence}%</span>
            </div>
            <div class="conf-bar-bg"><div class="conf-bar-fill" style="width:${Math.min(100, c.confidence)}%"></div></div>
            <div class="cond-meta">${escapeHtml(c.summary)}</div>
            ${attr}
            ${hubBtn}
          </div>`;
      })
      .join("");
    conditionsHtml = `<div class="condition-list"><div style="font-size:0.82rem;font-weight:700;color:var(--slate-700)">${condTitle}</div>${items}</div>`;
  }

  let careHtml = "";
  if (data.recommendations && data.recommendations.length) {
    const recTitle = state.lang === "hi" ? "अगले कदम व देखभाल:" : "Actionable Next Steps & Home Care:";
    careHtml = `
      <div style="margin-top:0.65rem">
        <div style="font-size:0.84rem;font-weight:700;color:var(--slate-800)">${recTitle}</div>
        <ul class="care-list">${data.recommendations.map((r) => `<li>${escapeHtml(r)}</li>`).join("")}</ul>
      </div>`;
  }

  let otcHtml = "";
  if (data.otc_safety_note) {
    otcHtml = `<div class="safety-box"><strong>${state.lang === "hi" ? "दवा सुरक्षा:" : "Medication Safety:"}</strong> ${escapeHtml(
      data.otc_safety_note
    )}</div>`;
  }

  let watchHtml = "";
  if (data.red_flag_watchouts && data.red_flag_watchouts.length && !isEmergency) {
    const wTitle = state.lang === "hi" ? "डॉक्टर/अस्पताल कब तुरंत जाएं:" : "Red-Flag Watchouts (Seek Urgent Care If):";
    watchHtml = `
      <div style="margin-top:0.65rem;font-size:0.83rem;color:#991B1B">
        <strong>${wTitle}</strong>
        <ul class="care-list" style="color:#991B1B">${data.red_flag_watchouts.map((w) => `<li>${escapeHtml(w)}</li>`).join("")}</ul>
      </div>`;
  }

  let followUpHtml = "";
  if (data.follow_up_questions && data.follow_up_questions.length) {
    followUpHtml = `<div class="followup-block">
      ${data.follow_up_questions
        .map(
          (fq, qIdx) => `
          <div class="followup-q">${escapeHtml(fq.question)}</div>
          <div class="quick-reply-row">
            ${(fq.quick_replies || [])
              .map(
                (qr, rIdx) =>
                  `<button type="button" class="qr-btn" data-qidx="${qIdx}" data-ridx="${rIdx}">${escapeHtml(qr.label)}</button>`
              )
              .join("")}
          </div>`
        )
        .join("")}
    </div>`;
  }

  const emergencyFooter = isEmergency
    ? `<div style="margin-top:0.8rem;padding-top:0.7rem;border-top:1px solid #FECACA;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem">
         <strong style="color:#991B1B;font-size:0.86rem">${
           state.lang === "hi" ? "आपातकालीन नंबर: 112 (राष्ट्रीय) | 108 (एम्बुलेंस)" : "Call Immediately: 112 (National) | 108 (Ambulance)"
         }</strong>
         <button type="button" class="btn btn-secondary btn-sm open-em-inline">${state.lang === "hi" ? "हेल्पलाइन देखें" : "View Helplines"}</button>
       </div>`
    : "";

  const metaLatency = data.inference_ms
    ? `<div style="margin-top:0.65rem;font-size:0.72rem;color:var(--slate-500);text-align:right">Custom ML Inference: ${data.inference_ms} ms</div>`
    : "";

  row.innerHTML = `
    <div class="bot-card ${isEmergency ? "emergency" : ""}">
      <div class="bot-reply-top">
        <div>${triageBadgeHtml}</div>
        <button type="button" class="tts-btn" title="Listen">🔊 ${state.lang === "hi" ? "सुनें" : "Listen"}</button>
      </div>
      <div class="bot-reply-text">${formatSimpleBold(data.reply)}</div>
      ${chipsHtml}
      ${conditionsHtml}
      ${careHtml}
      ${otcHtml}
      ${watchHtml}
      ${followUpHtml}
      ${emergencyFooter}
      ${metaLatency}
    </div>`;

  // Wire listeners
  row.querySelector(".tts-btn").addEventListener("click", () => speakText(data.reply));

  row.querySelectorAll(".hub-link-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.hubSearch = "";
      state.hubCategory = "all";
      switchView("hub");
      setTimeout(() => {
        const card = document.getElementById(`disease-card-${btn.dataset.hub}`);
        if (card) card.scrollIntoView({ behavior: "smooth", block: "center" });
      }, 150);
    });
  });

  const emBtn = row.querySelector(".open-em-inline");
  if (emBtn) {
    emBtn.addEventListener("click", () => document.getElementById("emergencyModal").classList.remove("hidden"));
  }

  row.querySelectorAll(".qr-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const fq = data.follow_up_questions[Number(btn.dataset.qidx)];
      const qr = fq.quick_replies[Number(btn.dataset.ridx)];
      btn.classList.add("selected");
      row.querySelectorAll(`.qr-btn[data-qidx="${btn.dataset.qidx}"]`).forEach((sib) => {
        sib.disabled = true;
      });
      sendChatMessage({
        message: qr.message,
        confirm_symptom_id: qr.confirm_symptom_id || null,
        negate_symptom_id: qr.negate_symptom_id || null,
        duration_override: qr.duration_override || null,
      });
    });
  });

  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
}

async function sendChatMessage(payload) {
  const msg = (payload.message || "").trim();
  if (!msg) return;

  if (state.view !== "chat") switchView("chat");

  appendUserBubble(msg);
  appendTypingIndicator();

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        session_id: state.sessionId,
        message: msg,
        language: state.lang,
        patient_context: getPatientContext(),
        confirm_symptom_id: payload.confirm_symptom_id || null,
        negate_symptom_id: payload.negate_symptom_id || null,
        duration_override: payload.duration_override || null,
      }),
    });
    const data = await res.json();
    removeTypingIndicator();
    appendAssistantCard(data);
    loadSessions();
    // Refresh title & live session symptom state bar
    const histRes = await fetch(`/api/history/${encodeURIComponent(state.sessionId)}`);
    const histData = await histRes.json();
    if (histData.title) document.getElementById("chatSessionTitle").textContent = histData.title;
    updateActiveSessionBar(histData.state);
  } catch (err) {
    removeTypingIndicator();
    appendAssistantCard({
      response_type: "greeting",
      reply:
        state.lang === "hi"
          ? "क्षमा करें, सर्वर से जुड़ने में समस्या हुई। कृपया पुनः प्रयास करें।"
          : "Sorry, there was an error reaching the triage service. Please try again.",
    });
    console.error(err);
  }
}

function startNewChat() {
  state.sessionId = generateSessionId();
  localStorage.setItem("hrs_session_id", state.sessionId);
  document.getElementById("chatSessionTitle").textContent = t("defaultChatTitle");
  document.getElementById("chatMessages").innerHTML = "";
  updateActiveSessionBar(null);
  appendGreetingCard();
  loadSessions();
}

/* Disease Awareness Hub */
async function loadDiseases() {
  if (!state.diseases.length) {
    const res = await fetch("/api/diseases");
    state.diseases = await res.json();
  }
  renderDiseaseHub();
}

function renderDiseaseHub() {
  const grid = document.getElementById("hubGrid");
  const q = state.hubSearch.trim().toLowerCase();
  const hi = state.lang === "hi";

  const filtered = state.diseases.filter((d) => {
    const catOk = state.hubCategory === "all" || d.category === state.hubCategory;
    if (!catOk) return false;
    if (!q) return true;
    const blob = [
      d.title_en,
      d.title_hi,
      d.overview_en,
      d.overview_hi,
      ...(d.early_signs_en || []),
      ...(d.early_signs_hi || []),
    ]
      .join(" ")
      .toLowerCase();
    return blob.includes(q);
  });

  if (!filtered.length) {
    grid.innerHTML = `<p style="color:var(--slate-500)">${
      hi ? "कोई मिलती-जुलती बीमारी नहीं मिली।" : "No matching conditions found."
    }</p>`;
    return;
  }

  grid.innerHTML = filtered
    .map((d) => {
      const title = hi ? d.title_hi : d.title_en;
      const tag = hi ? d.tag_hi : d.tag_en;
      const overview = hi ? d.overview_hi : d.overview_en;
      const signs = hi ? d.early_signs_hi : d.early_signs_en;
      const prev = hi ? d.prevention_hi : d.prevention_en;
      const care = hi ? d.when_to_seek_care_hi : d.when_to_seek_care_en;
      const myths = (d.myths_vs_facts || [])
        .map(
          (m) => `
          <div class="myth-box">
            <div><strong>${hi ? "मिथक:" : "Myth:"}</strong> ${escapeHtml(hi ? m.myth_hi : m.myth_en)}</div>
            <div style="margin-top:0.25rem;color:var(--teal-dark)"><strong>${hi ? "सत्य:" : "Fact:"}</strong> ${escapeHtml(
            hi ? m.fact_hi : m.fact_en
          )}</div>
          </div>`
        )
        .join("");

      return `
        <article class="disease-card" id="disease-card-${escapeHtml(d.id)}">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem">
            <h3 style="font-size:1.1rem;font-weight:800">${escapeHtml(title)}</h3>
            <span class="sym-chip">${escapeHtml(tag)}</span>
          </div>
          <p style="font-size:0.9rem;color:var(--slate-600)">${escapeHtml(overview)}</p>
          <div>
            <strong style="font-size:0.84rem">${hi ? "शुरुआती चेतावनी संकेत:" : "Early Warning Signs:"}</strong>
            <ul class="care-list">${signs.map((s) => `<li>${escapeHtml(s)}</li>`).join("")}</ul>
          </div>
          <div>
            <strong style="font-size:0.84rem">${hi ? "बचाव व स्वच्छता:" : "Prevention & Hygiene:"}</strong>
            <ul class="care-list">${prev.map((p) => `<li>${escapeHtml(p)}</li>`).join("")}</ul>
          </div>
          ${myths}
          <div class="safety-box" style="margin-top:auto"><strong>${hi ? "डॉक्टर से कब मिलें:" : "When to Seek Care:"}</strong> ${escapeHtml(
        care
      )}</div>
          <button type="button" class="btn btn-secondary btn-sm hub-screen-btn" data-signs="${escapeHtml(
            signs.slice(0, 3).join(", ")
          )}">${hi ? "इन लक्षणों की AI जांच करें →" : "Screen Similar Symptoms in AI Checker →"}</button>
        </article>`;
    })
    .join("");

  grid.querySelectorAll(".hub-screen-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const prefix = hi ? "मुझे ये लक्षण महसूस हो रहे हैं: " : "I am experiencing ";
      sendChatMessage({ message: prefix + btn.dataset.signs });
    });
  });
}

/* AI Model Insights */
async function loadModelInsights() {
  const wrap = document.getElementById("insightsContent");
  try {
    const res = await fetch("/api/model-insights");
    const m = await res.json();
    const hi = state.lang === "hi";
    const sc = m.symptom_classifier;
    const tc = m.text_classifier;
    const tr = m.triage_classifier;

    wrap.innerHTML = `
      <div class="grid-4" style="margin-bottom:1.5rem">
        <div class="stat-box">
          <div class="stat-val">${m.dataset.total_samples.toLocaleString()}</div>
          <div class="stat-lbl">${hi ? "कुल प्रशिक्षण सैंपल" : "Total Training Samples"}</div>
        </div>
        <div class="stat-box">
          <div class="stat-val">${m.dataset.num_diseases}</div>
          <div class="stat-lbl">${hi ? "क्लिनिकल रोग वर्ग" : "Disease Classes"}</div>
        </div>
        <div class="stat-box">
          <div class="stat-val">${(sc.benchmarks[0].test_macro_f1 * 100).toFixed(1)}%</div>
          <div class="stat-lbl">${hi ? "लक्षण मॉडल Macro-F1" : "Symptom Model Macro-F1"}</div>
        </div>
        <div class="stat-box">
          <div class="stat-val">${(sc.benchmarks[0].test_top3_accuracy * 100).toFixed(1)}%</div>
          <div class="stat-lbl">${hi ? "Top-3 सटीकता" : "Top-3 Recall Accuracy"}</div>
        </div>
      </div>

      <h3 style="font-size:1.05rem;font-weight:800;margin-bottom:0.65rem">${
        hi ? "1. लक्षण-से-रोग मॉडल बेंचमार्क (5-Fold CV + Unseen Test)" : "1. Symptom-to-Disease Model Benchmark (5-Fold CV + Unseen Test)"
      }</h3>
      <div class="table-wrap" style="margin-bottom:1.5rem">
        <table>
          <thead>
            <tr>
              <th>Model</th>
              <th>CV Macro-F1</th>
              <th>Test Accuracy</th>
              <th>Test Macro-F1</th>
              <th>Top-3 Accuracy</th>
              <th>Log Loss</th>
            </tr>
          </thead>
          <tbody>
            ${sc.benchmarks
              .map(
                (b, idx) => `
              <tr style="${idx === 0 ? "background:var(--teal-soft);font-weight:700" : ""}">
                <td>${escapeHtml(b.model)} ${idx === 0 ? "★" : ""}</td>
                <td>${b.cv_macro_f1_mean} ± ${b.cv_macro_f1_std}</td>
                <td>${(b.test_accuracy * 100).toFixed(2)}%</td>
                <td>${(b.test_macro_f1 * 100).toFixed(2)}%</td>
                <td>${(b.test_top3_accuracy * 100).toFixed(2)}%</td>
                <td>${b.test_log_loss}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>

      <div class="grid-2">
        <div>
          <h3 style="font-size:1.05rem;font-weight:800;margin-bottom:0.65rem">${
            hi ? "2. बहुभाषी टेक्स्ट क्लासिफायर (स्लाइस विश्लेषण)" : "2. Multilingual Free-Text Classifier (Language Slices)"
          }</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Language Slice</th><th>Test Samples</th><th>Accuracy</th><th>Macro-F1</th></tr></thead>
              <tbody>
                ${Object.entries(tc.language_slices)
                  .map(
                    ([langKey, s]) => `
                  <tr>
                    <td><strong>${langKey.toUpperCase()}</strong></td>
                    <td>${s.samples}</td>
                    <td>${(s.accuracy * 100).toFixed(2)}%</td>
                    <td>${(s.macro_f1 * 100).toFixed(2)}%</td>
                  </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>

        <div>
          <h3 style="font-size:1.05rem;font-weight:800;margin-bottom:0.65rem">${
            hi ? "3. ट्राइएज प्राथमिकता मॉडल (GradientBoosting)" : "3. Clinical Triage Urgency Benchmark"
          }</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Model</th><th>Accuracy</th><th>Macro-F1</th><th>High-Urgency Recall</th></tr></thead>
              <tbody>
                ${tr.benchmarks
                  .map(
                    (b) => `
                  <tr>
                    <td>${escapeHtml(b.model)}</td>
                    <td>${(b.test_accuracy * 100).toFixed(2)}%</td>
                    <td>${(b.test_macro_f1 * 100).toFixed(2)}%</td>
                    <td>${(b.high_urgency_recall * 100).toFixed(2)}%</td>
                  </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="grid-2" style="margin-top:1.5rem">
        <div>
          <h3 style="font-size:1.05rem;font-weight:800;margin-bottom:0.65rem">${
            hi ? "4. ट्राइएज कन्फ्यूजन मैट्रिक्स (Unseen Test Set)" : "4. Triage Confusion Matrix (Unseen Test Set)"
          }</h3>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Actual \\ Predicted</th>
                  ${(tr.confusion_matrix_labels || []).map((lbl) => `<th>${escapeHtml(lbl.toUpperCase())}</th>`).join("")}
                </tr>
              </thead>
              <tbody>
                ${(tr.confusion_matrix || [])
                  .map(
                    (row, rIdx) => `
                  <tr>
                    <td><strong>${escapeHtml((tr.confusion_matrix_labels[rIdx] || "").toUpperCase())}</strong></td>
                    ${row
                      .map(
                        (val, cIdx) => `<td class="${rIdx === cIdx ? "cm-cell-diag" : ""}">${val}</td>`
                      )
                      .join("")}
                  </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>

        <div>
          <h3 style="font-size:1.05rem;font-weight:800;margin-bottom:0.65rem">${
            hi ? "5. सबसे चुनौतीपूर्ण रोग वर्ग (Lowest F1)" : "5. Most Overlapping Disease Classes (Lowest Test F1)"
          }</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Disease Class</th><th>Precision</th><th>Recall</th><th>F1-Score</th></tr></thead>
              <tbody>
                ${(sc.lowest_f1_classes || [])
                  .map(
                    (cls) => `
                  <tr>
                    <td><strong>${escapeHtml(cls.disease)}</strong></td>
                    <td>${(cls.precision * 100).toFixed(1)}%</td>
                    <td>${(cls.recall * 100).toFixed(1)}%</td>
                    <td>${(cls.f1 * 100).toFixed(1)}%</td>
                  </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    `;
  } catch (err) {
    wrap.innerHTML = `<p style="color:#DC2626">Unable to load model insights.</p>`;
  }
}

/* Doctor Visit Summary Export */
async function openSummaryModal() {
  const modal = document.getElementById("summaryModal");
  const body = document.getElementById("summaryBody");
  modal.classList.remove("hidden");
  body.innerHTML = "Loading...";

  try {
    const res = await fetch(`/api/summary/${encodeURIComponent(state.sessionId)}?language=${encodeURIComponent(state.lang)}`);
    if (!res.ok) {
      body.innerHTML =
        state.lang === "hi"
          ? "सारांश बनाने के लिए पहले अपने लक्षणों की जांच शुरू करें।"
          : "Please enter symptoms in the chat first to generate a Doctor Visit Summary.";
      state.latestSummaryText = "";
      return;
    }
    const s = await res.json();
    const conds = (s.possible_conditions || []).map((c) => `${c.name} (${c.confidence}%)`).join("; ");
    state.latestSummaryText = [
      `HAR-ROG SATHI Pre-Consultation Summary`,
      `Title: ${s.title}`,
      `Age Group: ${s.patient_context?.age_group || "adult"} | Pregnant: ${s.patient_context?.pregnant ? "Yes" : "No"} | Chronic: ${(s.patient_context?.chronic_conditions || []).join(", ") || "None"}`,
      `Duration: ${s.duration_bucket}`,
      `Active Symptoms: ${(s.confirmed_symptoms || []).join(", ") || "None"}`,
      `Ruled-Out Symptoms: ${(s.negated_symptoms || []).join(", ") || "None"}`,
      `Triage Level: ${s.triage_level || "Pending clarification"}`,
      `Aligned Patterns (Educational): ${conds || "N/A"}`,
      `Safety Note: ${s.otc_safety_note || "N/A"}`,
    ].join("\n");

    body.innerHTML = `
      <div style="display:grid;gap:0.55rem;background:var(--bg);padding:1rem;border-radius:12px;border:1px solid var(--border)">
        <div><strong>Consultation:</strong> ${escapeHtml(s.title)}</div>
        <div><strong>Patient Context:</strong> ${escapeHtml(s.patient_context?.age_group || "adult")} | Pregnant: ${
      s.patient_context?.pregnant ? "Yes" : "No"
    } | Chronic: ${escapeHtml((s.patient_context?.chronic_conditions || []).join(", ") || "None")}</div>
        <div><strong>Duration:</strong> ${escapeHtml(s.duration_bucket)}</div>
        <div><strong>Confirmed Symptoms:</strong> ${escapeHtml((s.confirmed_symptoms || []).join(", ") || "None")}</div>
        <div><strong>Negated / Absent:</strong> ${escapeHtml((s.negated_symptoms || []).join(", ") || "None")}</div>
        <div><strong>Triage Level:</strong> <span class="triage-badge triage-${s.triage_level || "low"}">${escapeHtml(
      s.triage_level || "pending"
    )}</span></div>
        <div><strong>Aligned Patterns:</strong> ${escapeHtml(conds || "Pending clarification")}</div>
        ${s.otc_safety_note ? `<div class="safety-box">${escapeHtml(s.otc_safety_note)}</div>` : ""}
      </div>
    `;
  } catch (err) {
    body.innerHTML = "Error loading summary.";
  }
}

/* Voice Input via Web Speech API */
function setupVoiceInput() {
  const voiceBtn = document.getElementById("voiceBtn");
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRec) {
    voiceBtn.title = "Voice input not supported in this browser";
    voiceBtn.style.opacity = "0.5";
    return;
  }

  voiceBtn.addEventListener("click", () => {
    if (state.isListening && state.recognition) {
      state.recognition.stop();
      return;
    }
    const rec = new SpeechRec();
    rec.lang = state.lang === "hi" ? "hi-IN" : "en-IN";
    rec.interimResults = false;
    rec.maxAlternatives = 1;
    state.recognition = rec;
    state.isListening = true;
    voiceBtn.classList.add("listening");

    rec.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      const input = document.getElementById("chatInput");
      input.value = (input.value ? input.value + " " : "") + transcript;
      input.focus();
    };
    rec.onerror = () => {
      state.isListening = false;
      voiceBtn.classList.remove("listening");
    };
    rec.onend = () => {
      state.isListening = false;
      voiceBtn.classList.remove("listening");
    };
    rec.start();
  });
}

/* Init */
document.addEventListener("DOMContentLoaded", () => {
  // Navigation
  document.querySelectorAll("[data-nav]").forEach((el) => {
    el.addEventListener("click", (e) => {
      e.preventDefault();
      switchView(el.dataset.nav);
    });
  });

  // Language switcher
  document.querySelectorAll(".lang-opt").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.lang = btn.dataset.lang;
      localStorage.setItem("hrs_lang", state.lang);
      applyTranslations();
      if (state.view === "chat") loadHistory(state.sessionId);
    });
  });

  // Chronic condition pills & patient context persistence
  document.getElementById("ctxAge").addEventListener("change", persistPatientContext);
  document.getElementById("ctxPregnant").addEventListener("change", persistPatientContext);
  document.querySelectorAll(".chronic-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      const c = pill.dataset.cond;
      if (state.chronicConditions.has(c)) {
        state.chronicConditions.delete(c);
        pill.classList.remove("active");
      } else {
        state.chronicConditions.add(c);
        pill.classList.add("active");
      }
      persistPatientContext();
    });
  });

  // New chat
  document.getElementById("newChatBtn").addEventListener("click", startNewChat);

  // Chat form submit & Enter key
  const chatInput = document.getElementById("chatInput");
  document.getElementById("chatForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const val = chatInput.value;
    chatInput.value = "";
    sendChatMessage({ message: val });
  });
  chatInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      document.getElementById("chatForm").requestSubmit();
    }
  });

  // Hub filters & search
  document.getElementById("hubSearch").addEventListener("input", (e) => {
    state.hubSearch = e.target.value;
    renderDiseaseHub();
  });
  document.querySelectorAll(".filter-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      state.hubCategory = pill.dataset.cat;
      document.querySelectorAll(".filter-pill").forEach((p) => p.classList.toggle("active", p === pill));
      renderDiseaseHub();
    });
  });

  // Modals
  document.getElementById("openEmergencyBtn").addEventListener("click", () => {
    document.getElementById("emergencyModal").classList.remove("hidden");
  });
  document.getElementById("closeEmergencyBtn").addEventListener("click", () => {
    document.getElementById("emergencyModal").classList.add("hidden");
  });
  document.getElementById("exportSummaryBtn").addEventListener("click", openSummaryModal);
  document.getElementById("closeSummaryBtn").addEventListener("click", () => {
    document.getElementById("summaryModal").classList.add("hidden");
  });
  document.getElementById("copySummaryBtn").addEventListener("click", async () => {
    if (state.latestSummaryText) {
      await navigator.clipboard.writeText(state.latestSummaryText);
      const btn = document.getElementById("copySummaryBtn");
      const orig = btn.textContent;
      btn.textContent = state.lang === "hi" ? "कॉपी हो गया ✓" : "Copied ✓";
      setTimeout(() => (btn.textContent = orig), 1500);
    }
  });
  document.getElementById("printSummaryBtn").addEventListener("click", () => window.print());

  // Close modal on backdrop click
  ["emergencyModal", "summaryModal"].forEach((id) => {
    document.getElementById(id).addEventListener("click", (e) => {
      if (e.target.id === id) e.target.classList.add("hidden");
    });
  });

  setupVoiceInput();
  applyTranslations();
  initLandingAnimations();
  initDynamicPlatform();

  // Interactive hero preview tabs (live ML API)
  document.querySelectorAll(".preview-tab").forEach((tab) => {
    tab.addEventListener("click", () => renderHeroPreviewScenario(tab.dataset.scenario));
  });

  // Preview "Test in Checker" CTA
  document.getElementById("previewRunLiveBtn").addEventListener("click", () => {
    const query = (PREVIEW_QUERIES[state.previewScenario || "dengue"] || PREVIEW_QUERIES.dengue)[state.lang];
    sendChatMessage({ message: query });
  });

  // Landing instant-triage quick pills
  document.querySelectorAll(".try-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      const msg = state.lang === "hi" ? pill.dataset.tryHi : pill.dataset.tryEn;
      sendChatMessage({ message: msg });
    });
  });
});
