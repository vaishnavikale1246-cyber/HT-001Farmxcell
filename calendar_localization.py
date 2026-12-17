"""Safe Hindi and Marathi fallbacks for smart-calendar records.

Reviewed database translations take precedence. These phrases prevent English
seed content from leaking into a Hindi or Marathi calendar before every record
has received an administrator-authored translation.
"""


ACTIVITY_TYPES = {
    'hi': {
        'planning': 'खेत की योजना', 'sowing': 'बुवाई', 'planting': 'रोपण',
        'transplanting': 'पौध रोपाई', 'fertilizer': 'उर्वरक प्रबंधन',
        'irrigation': 'सिंचाई', 'weed': 'खरपतवार प्रबंधन',
        'fieldwork': 'खेत का कार्य', 'monitoring': 'फसल निगरानी',
        'harvest': 'कटाई',
    },
    'mr': {
        'planning': 'शेत नियोजन', 'sowing': 'पेरणी', 'planting': 'लागवड',
        'transplanting': 'पुनर्लागवड', 'fertilizer': 'खत व्यवस्थापन',
        'irrigation': 'सिंचन', 'weed': 'तण व्यवस्थापन',
        'fieldwork': 'शेतातील काम', 'monitoring': 'पीक निरीक्षण',
        'harvest': 'कापणी',
    },
}

STAGES = {
    'hi': {
        'Pre-sowing': 'बुवाई से पहले', 'Pre-planting': 'रोपण से पहले',
        'Nursery preparation': 'नर्सरी की तैयारी', 'Nursery': 'नर्सरी',
        'Establishment': 'फसल स्थापना', 'Seedling': 'पौध अवस्था',
        'Early establishment': 'प्रारंभिक स्थापना',
        'Early vegetative': 'प्रारंभिक वानस्पतिक वृद्धि',
        'Vegetative': 'वानस्पतिक वृद्धि', 'Vegetative growth': 'वानस्पतिक वृद्धि',
        'Flowering': 'फूल अवस्था', 'Maturity': 'परिपक्वता',
        'Fruit maturity': 'फल परिपक्वता', 'Pod development': 'फली विकास',
        'Tuber initiation': 'कंद बनना', 'Tuber bulking': 'कंद वृद्धि',
        'Bulb development': 'कंद विकास', 'Tillering': 'कल्ले निकलना',
        'Boll opening': 'टिंडे खुलना',
    },
    'mr': {
        'Pre-sowing': 'पेरणीपूर्व', 'Pre-planting': 'लागवडपूर्व',
        'Nursery preparation': 'रोपवाटिका तयारी', 'Nursery': 'रोपवाटिका',
        'Establishment': 'पीक स्थापना', 'Seedling': 'रोप अवस्था',
        'Early establishment': 'प्रारंभिक स्थापना',
        'Early vegetative': 'प्रारंभिक शाकीय वाढ',
        'Vegetative': 'शाकीय वाढ', 'Vegetative growth': 'शाकीय वाढ',
        'Flowering': 'फुलोरा', 'Maturity': 'परिपक्वता',
        'Fruit maturity': 'फळ परिपक्वता', 'Pod development': 'शेंग विकास',
        'Tuber initiation': 'कंद निर्मिती', 'Tuber bulking': 'कंद वाढ',
        'Bulb development': 'कंद विकास', 'Tillering': 'फुटवे येणे',
        'Boll opening': 'बोंडे फुटणे',
    },
}

GUIDANCE = {
    'hi': {
        'planning': 'मिट्टी की जाँच, जल निकासी और स्थानीय कृषि सलाह देखकर खेत तैयार करें।',
        'sowing': 'स्थानीय रूप से सुझाए गए स्वस्थ बीज को सही नमी और दूरी पर बोएँ।',
        'planting': 'स्वस्थ रोपण सामग्री को उचित गहराई, दूरी और मिट्टी की नमी में लगाएँ।',
        'transplanting': 'स्वस्थ पौधों की सावधानी से रोपाई करें और स्थापना तक नमी बनाए रखें।',
        'fertilizer': 'मिट्टी की जाँच और फसल की अवस्था के अनुसार संतुलित पोषक तत्व दें।',
        'irrigation': 'मिट्टी की नमी देखें; जलभराव और गंभीर नमी की कमी दोनों से बचें।',
        'weed': 'फसल को नुकसान पहुँचाए बिना खरपतवार की समय पर रोकथाम करें।',
        'fieldwork': 'फसल की वृद्धि जाँचें और स्थानीय सलाह के अनुसार जरूरी खेत कार्य करें।',
        'monitoring': 'प्रतिनिधि पौधों की नियमित जाँच करें और संदिग्ध लक्षण की विशेषज्ञ से पुष्टि कराएँ।',
        'harvest': 'परिपक्वता और सूखे मौसम की पुष्टि करके सावधानी से कटाई और सुरक्षित भंडारण करें।',
    },
    'mr': {
        'planning': 'माती परीक्षण, निचरा आणि स्थानिक कृषी सल्ला पाहून शेत तयार करा.',
        'sowing': 'स्थानिक शिफारशीचे निरोगी बियाणे योग्य ओलावा व अंतरावर पेरा.',
        'planting': 'निरोगी लागवड साहित्य योग्य खोली, अंतर आणि मातीच्या ओलाव्यात लावा.',
        'transplanting': 'निरोगी रोपांची काळजीपूर्वक पुनर्लागवड करा आणि स्थिर होईपर्यंत ओलावा राखा.',
        'fertilizer': 'माती परीक्षण आणि पिकाच्या अवस्थेनुसार संतुलित अन्नद्रव्ये द्या.',
        'irrigation': 'मातीचा ओलावा तपासा; पाणी साचणे आणि तीव्र ओलावा कमतरता टाळा.',
        'weed': 'पिकाला इजा न करता वेळेवर तण नियंत्रण करा.',
        'fieldwork': 'पिकाची वाढ तपासा आणि स्थानिक सल्ल्यानुसार आवश्यक शेतकाम करा.',
        'monitoring': 'नमुना झाडांची नियमित पाहणी करा आणि संशयित लक्षणांची तज्ज्ञाकडून खात्री करा.',
        'harvest': 'परिपक्वता व कोरडे हवामान तपासून काळजीपूर्वक कापणी आणि सुरक्षित साठवण करा.',
    },
}

DISEASES = {
    'hi': {
        'Downy mildew monitoring': 'मृदुरोमिल आसिता की निगरानी',
        'Fusarium wilt monitoring': 'फ्यूजेरियम उकठा की निगरानी',
        'Yellow mosaic monitoring': 'पीला मोज़ेक रोग की निगरानी',
        'Leaf spot and rust monitoring': 'पत्ती धब्बा और रतुआ की निगरानी',
        'Late blight monitoring': 'पछेती झुलसा की निगरानी',
        'Early blight monitoring': 'अगेती झुलसा की निगरानी',
        'Purple blotch monitoring': 'बैंगनी धब्बा रोग की निगरानी',
        'Rust and foliar blight monitoring': 'रतुआ और पत्ती झुलसा की निगरानी',
        'Rice blast monitoring': 'धान ब्लास्ट रोग की निगरानी',
        'Bacterial leaf blight monitoring': 'जीवाणु पत्ती झुलसा की निगरानी',
        'Pink bollworm monitoring': 'गुलाबी सुंडी की निगरानी',
    },
    'mr': {
        'Downy mildew monitoring': 'केवडा रोग निरीक्षण',
        'Fusarium wilt monitoring': 'फ्युजेरियम मर रोग निरीक्षण',
        'Yellow mosaic monitoring': 'पिवळा मोझॅक रोग निरीक्षण',
        'Leaf spot and rust monitoring': 'पानांवरील ठिपके व तांबेरा निरीक्षण',
        'Late blight monitoring': 'उशिरा येणारा करपा निरीक्षण',
        'Early blight monitoring': 'लवकर येणारा करपा निरीक्षण',
        'Purple blotch monitoring': 'जांभळा करपा निरीक्षण',
        'Rust and foliar blight monitoring': 'तांबेरा व पान करपा निरीक्षण',
        'Rice blast monitoring': 'भात करपा रोग निरीक्षण',
        'Bacterial leaf blight monitoring': 'जिवाणूजन्य पान करपा निरीक्षण',
        'Pink bollworm monitoring': 'गुलाबी बोंडअळी निरीक्षण',
    },
}


def localize_activity(language, activity_type, stage, priority='normal'):
    if language not in ACTIVITY_TYPES:
        return None
    localized_type = ACTIVITY_TYPES[language].get(
        activity_type, 'कृषि कार्य' if language == 'hi' else 'शेती काम'
    )
    localized_stage = STAGES[language].get(
        stage, 'फसल वृद्धि चरण' if language == 'hi' else 'पीक वाढीचा टप्पा'
    )
    guidance = GUIDANCE[language].get(
        activity_type, GUIDANCE[language]['fieldwork']
    )
    return {
        'type': localized_type,
        'stage': localized_stage,
        'title': f'{localized_type} — {localized_stage}',
        'guidance': guidance,
        'priority': (
            ('उच्च' if priority == 'high' else 'सामान्य')
            if language == 'hi'
            else ('उच्च' if priority == 'high' else 'सामान्य')
        ),
    }


def localize_risk(language, disease_name):
    if language not in DISEASES:
        return None
    return {
        'disease': DISEASES[language].get(
            disease_name,
            'फसल रोग की निगरानी' if language == 'hi' else 'पीक रोग निरीक्षण',
        ),
        'level': 'निगरानी' if language == 'hi' else 'निरीक्षण',
        'conditions': (
            'नमी, लगातार पत्ती गीली रहना और अनुकूल मौसम रोग का जोखिम बढ़ा सकते हैं।'
            if language == 'hi'
            else 'आर्द्रता, पाने दीर्घकाळ ओली राहणे आणि अनुकूल हवामान रोगाचा धोका वाढवू शकते.'
        ),
        'symptoms': (
            'पत्तियों, तनों और फल पर असामान्य धब्बे, रंग बदलना, मुरझाना या क्षति देखें।'
            if language == 'hi'
            else 'पाने, खोड आणि फळांवर असामान्य ठिपके, रंगबदल, मर किंवा नुकसान तपासा.'
        ),
        'precautions': (
            ['खेत की नियमित जाँच करें', 'जल निकासी और खेत की सफाई बनाए रखें',
             'उपचार से पहले लक्षणों की विशेषज्ञ से पुष्टि कराएँ']
            if language == 'hi'
            else ['शेताची नियमित पाहणी करा', 'निचरा आणि शेत स्वच्छता राखा',
                  'उपचारापूर्वी तज्ज्ञाकडून लक्षणांची खात्री करा']
        ),
        'monitoring_frequency': (
            'सप्ताह में एक बार और प्रतिकूल मौसम के बाद जाँच करें'
            if language == 'hi'
            else 'आठवड्यातून एकदा आणि प्रतिकूल हवामानानंतर पाहणी करा'
        ),
    }


def localize_region(language):
    if language == 'hi':
        return 'भारत के लिए सामान्य कृषि संदर्भ'
    if language == 'mr':
        return 'भारतासाठी सामान्य कृषी संदर्भ'
    return None
