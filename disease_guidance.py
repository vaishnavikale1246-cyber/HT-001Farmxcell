"""Structured, localized disease and nutrient guidance for model predictions.

Fertilizer guidance is intentionally conditional.  A leaf-image classification
does not diagnose a nutrient deficiency, and fertilizer does not cure fungal,
bacterial, viral, or mite problems.
"""


SUPPORTED_LANGUAGES = ('en', 'hi', 'mr')


def _localized(options, language):
    language = language if language in SUPPORTED_LANGUAGES else 'en'
    return options.get(language) or options['en']


ETIOLOGY_BY_LABEL = {
    'Orange___Haunglongbing_(Citrus_greening)': 'hlb',
    'Peach___Bacterial_spot': 'bacterial',
    'Pepper,_bell___Bacterial_spot': 'bacterial',
    'Tomato___Bacterial_spot': 'bacterial',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': 'viral',
    'Tomato___Tomato_mosaic_virus': 'viral',
    'Tomato___Spider_mites Two-spotted_spider_mite': 'mite',
}


SYMPTOM_PROFILE_BY_LABEL = {
    'Apple___Apple_scab': 'apple_scab',
    'Apple___Black_rot': 'black_rot',
    'Apple___Cedar_apple_rust': 'cedar_rust',
    'Cherry_(including_sour)___Powdery_mildew': 'powdery_mildew',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot': 'gray_leaf_spot',
    'Corn_(maize)___Common_rust_': 'common_rust',
    'Corn_(maize)___Northern_Leaf_Blight': 'northern_leaf_blight',
    'Grape___Black_rot': 'black_rot',
    'Grape___Esca_(Black_Measles)': 'grape_esca',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': 'grape_leaf_blight',
    'Orange___Haunglongbing_(Citrus_greening)': 'citrus_greening',
    'Peach___Bacterial_spot': 'bacterial_spot',
    'Pepper,_bell___Bacterial_spot': 'bacterial_spot',
    'Potato___Early_blight': 'early_blight',
    'Potato___Late_blight': 'late_blight',
    'Squash___Powdery_mildew': 'powdery_mildew',
    'Strawberry___Leaf_scorch': 'strawberry_leaf_scorch',
    'Tomato___Bacterial_spot': 'bacterial_spot',
    'Tomato___Early_blight': 'early_blight',
    'Tomato___Late_blight': 'late_blight',
    'Tomato___Leaf_Mold': 'leaf_mold',
    'Tomato___Septoria_leaf_spot': 'septoria',
    'Tomato___Spider_mites Two-spotted_spider_mite': 'spider_mites',
    'Tomato___Target_Spot': 'target_spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': 'yellow_leaf_curl',
    'Tomato___Tomato_mosaic_virus': 'mosaic_virus',
}


SYMPTOM_TEXT = {
    'healthy': {
        'en': ['No supported disease pattern was prominent in the uploaded leaf.', 'Check several leaves for hidden spots, pests, wilting, or colour changes that may not be visible in this image.'],
        'hi': ['अपलोड की गई पत्ती में कोई समर्थित रोग पैटर्न प्रमुख नहीं था।', 'कई पत्तियों पर छिपे धब्बे, कीट, मुरझाना या रंग बदलाव देखें जो इस चित्र में न दिखे हों।'],
        'mr': ['अपलोड केलेल्या पानात कोणत्याही समर्थित रोगाचा ठळक नमुना दिसला नाही.', 'या चित्रात न दिसलेले ठिपके, कीड, कोमेजणे किंवा रंगबदल इतर अनेक पानांवर तपासा.'],
    },
    'apple_scab': {
        'en': ['Olive-green to brown leaf spots that may become dark and scabby.', 'Affected leaves can curl or drop; fruit may develop corky lesions.'],
        'hi': ['पत्तियों पर जैतूनी-हरे से भूरे धब्बे, जो बाद में गहरे और खुरदरे हो सकते हैं।', 'प्रभावित पत्तियाँ मुड़ या गिर सकती हैं और फलों पर कॉर्क जैसे घाव बन सकते हैं।'],
        'mr': ['पानांवर ऑलिव्ह-हिरवे ते तपकिरी ठिपके दिसतात व नंतर ते गडद, खरखरीत होऊ शकतात.', 'बाधित पाने वाकू किंवा गळू शकतात आणि फळांवर खरबरीत चट्टे पडू शकतात.'],
    },
    'black_rot': {
        'en': ['Brown or purple-edged leaf spots that enlarge as tissue dies.', 'Fruit may shrivel, darken, or remain as dried mummies; shoots may develop lesions.'],
        'hi': ['पत्तियों पर भूरे या बैंगनी किनारे वाले धब्बे बढ़ते हैं और ऊतक सूखता है।', 'फल सिकुड़कर काले पड़ सकते हैं या सूखे ममी जैसे रह सकते हैं; टहनियों पर घाव बन सकते हैं।'],
        'mr': ['पानांवरील तपकिरी किंवा जांभळ्या कडेचे ठिपके वाढून ऊतक सुकते.', 'फळे आकसून काळी पडू शकतात किंवा वाळलेली राहतात; कोंबांवर चट्टे दिसू शकतात.'],
    },
    'cedar_rust': {
        'en': ['Bright yellow-orange spots form on upper leaf surfaces.', 'Orange tube-like structures may appear below the spots; fruit can be distorted.'],
        'hi': ['पत्ती की ऊपरी सतह पर चमकीले पीले-नारंगी धब्बे बनते हैं।', 'धब्बों के नीचे नारंगी नलिकाएँ दिख सकती हैं और फल विकृत हो सकते हैं।'],
        'mr': ['पानांच्या वरच्या बाजूस तेजस्वी पिवळे-नारिंगी ठिपके दिसतात.', 'ठिपक्यांच्या खाली नारिंगी नलिकांसारखी वाढ दिसू शकते आणि फळे विकृत होऊ शकतात.'],
    },
    'powdery_mildew': {
        'en': ['White, powder-like fungal growth appears on leaves or young shoots.', 'Leaves may yellow, curl, dry early, or show reduced growth.'],
        'hi': ['पत्तियों या कोमल टहनियों पर सफेद चूर्ण जैसा फफूंद बढ़ता है।', 'पत्तियाँ पीली, मुड़ी या समय से पहले सूख सकती हैं और वृद्धि घट सकती है।'],
        'mr': ['पाने किंवा कोवळ्या कोंबांवर पांढरी भुकटीसारखी बुरशी दिसते.', 'पाने पिवळी पडून वाकू किंवा लवकर सुकू शकतात आणि वाढ कमी होऊ शकते.'],
    },
    'gray_leaf_spot': {
        'en': ['Small rectangular tan-gray lesions develop between maize leaf veins.', 'Lesions can merge and blight large portions of the leaf.'],
        'hi': ['मक्का की पत्ती की नसों के बीच छोटे आयताकार भूरे-धूसर घाव बनते हैं।', 'घाव मिलकर पत्ती के बड़े भाग को झुलसा सकते हैं।'],
        'mr': ['मक्याच्या पानांच्या शिरांमध्ये लहान आयताकृती फिकट-करडे चट्टे दिसतात.', 'हे चट्टे एकत्र येऊन पानाचा मोठा भाग करपू शकतो.'],
    },
    'common_rust': {
        'en': ['Small cinnamon-brown, powdery pustules occur on both leaf surfaces.', 'Heavy infection can yellow leaves and reduce active green tissue.'],
        'hi': ['पत्ती की दोनों सतहों पर छोटे दालचीनी-भूरे चूर्णयुक्त फफोले बनते हैं।', 'गंभीर संक्रमण में पत्तियाँ पीली होती हैं और हरा सक्रिय भाग घटता है।'],
        'mr': ['पानांच्या दोन्ही बाजूंवर लहान दालचिनी-तपकिरी भुकटीयुक्त फोड दिसतात.', 'तीव्र संसर्गात पाने पिवळी पडतात आणि हिरवा कार्यक्षम भाग कमी होतो.'],
    },
    'northern_leaf_blight': {
        'en': ['Long, gray-green to tan cigar-shaped lesions form on maize leaves.', 'Lesions enlarge and can destroy large areas of leaf tissue.'],
        'hi': ['मक्का की पत्तियों पर लंबे, धूसर-हरे से भूरे सिगार जैसे घाव बनते हैं।', 'घाव बढ़कर पत्ती के बड़े भाग को नष्ट कर सकते हैं।'],
        'mr': ['मक्याच्या पानांवर लांब, करड्या-हिरव्या ते तपकिरी सिगारसारखे चट्टे दिसतात.', 'चट्टे वाढून पानाचा मोठा भाग नष्ट करू शकतात.'],
    },
    'grape_esca': {
        'en': ['Leaves may develop yellow or red tiger-stripe patterns between veins.', 'Berries can show dark measles-like spots and vines may suddenly wilt.'],
        'hi': ['नसों के बीच पीली या लाल बाघ-धारी जैसी बनावट दिख सकती है।', 'अंगूर पर काले खसरे जैसे धब्बे बन सकते हैं और बेल अचानक मुरझा सकती है।'],
        'mr': ['पानांच्या शिरांमध्ये पिवळे किंवा लाल वाघपट्ट्यासारखे नमुने दिसू शकतात.', 'द्राक्षांवर काळे मीजल्ससारखे ठिपके पडू शकतात आणि वेल अचानक कोमेजू शकते.'],
    },
    'grape_leaf_blight': {
        'en': ['Angular reddish-brown leaf spots develop dark margins.', 'Spots may merge, dry the leaf, and cause early leaf fall.'],
        'hi': ['पत्तियों पर कोणीय लाल-भूरे धब्बे गहरे किनारों के साथ बनते हैं।', 'धब्बे मिलकर पत्ती सुखा सकते हैं और समय से पहले पत्ती गिरा सकते हैं।'],
        'mr': ['पानांवर कोनीय लालसर-तपकिरी, गडद कडेचे ठिपके दिसतात.', 'ठिपके एकत्र येऊन पान सुकू शकते आणि लवकर पानगळ होऊ शकते.'],
    },
    'citrus_greening': {
        'en': ['Leaves show uneven, asymmetrical blotchy mottling across the midrib.', 'Shoots may yellow and fruit may be small, lopsided, poorly coloured, and bitter.'],
        'hi': ['मध्य शिरा के दोनों ओर असमान, विषम पीले-हरे चकत्ते दिखते हैं।', 'टहनियाँ पीली हो सकती हैं और फल छोटे, टेढ़े, अधपके रंग तथा कड़वे हो सकते हैं।'],
        'mr': ['मध्यशिरेच्या दोन्ही बाजूंना असमान पिवळे-हिरवे चट्टे दिसतात.', 'कोंब पिवळे पडू शकतात आणि फळे लहान, वाकडी, कमी रंगाची व कडू होऊ शकतात.'],
    },
    'bacterial_spot': {
        'en': ['Small water-soaked spots become dark, angular, or surrounded by yellow tissue.', 'Fruit may develop raised, scabby lesions and leaves can drop.'],
        'hi': ['छोटे पानी-भीगे धब्बे गहरे या कोणीय होते हैं और उनके आसपास पीलापन हो सकता है।', 'फलों पर उभरे खुरदरे घाव बन सकते हैं और पत्तियाँ गिर सकती हैं।'],
        'mr': ['लहान पाणीदार ठिपके गडद किंवा कोनीय होतात व भोवती पिवळेपणा दिसू शकतो.', 'फळांवर उंचवट्याचे खरबरीत चट्टे पडू शकतात आणि पाने गळू शकतात.'],
    },
    'early_blight': {
        'en': ['Older lower leaves develop brown spots with concentric target-like rings.', 'Yellowing spreads around lesions and severe infection can defoliate plants.'],
        'hi': ['पुरानी निचली पत्तियों पर लक्ष्य जैसे गोल छल्लों वाले भूरे धब्बे बनते हैं।', 'घावों के आसपास पीलापन फैलता है और गंभीर संक्रमण में पत्तियाँ झड़ सकती हैं।'],
        'mr': ['जुन्या खालच्या पानांवर लक्ष्याकार वर्तुळे असलेले तपकिरी ठिपके दिसतात.', 'चट्ट्यांभोवती पिवळेपणा वाढतो आणि तीव्र संसर्गात पाने गळू शकतात.'],
    },
    'late_blight': {
        'en': ['Irregular water-soaked lesions rapidly turn brown or black.', 'In humid weather, pale fungal growth may appear beneath lesions and plants can collapse quickly.'],
        'hi': ['अनियमित पानी-भीगे घाव तेजी से भूरे या काले हो जाते हैं।', 'नम मौसम में घावों के नीचे हल्की फफूंद दिख सकती है और पौधा तेजी से गिर सकता है।'],
        'mr': ['अनियमित पाणीदार चट्टे वेगाने तपकिरी किंवा काळे होतात.', 'दमट हवेत चट्ट्यांच्या खाली फिकट बुरशी दिसू शकते आणि झाड लवकर कोसळू शकते.'],
    },
    'strawberry_leaf_scorch': {
        'en': ['Numerous small purple spots form on older strawberry leaves.', 'Spot centres turn brown and merge, giving leaves a scorched appearance.'],
        'hi': ['पुरानी स्ट्रॉबेरी पत्तियों पर अनेक छोटे बैंगनी धब्बे बनते हैं।', 'धब्बों के केंद्र भूरे होकर मिलते हैं और पत्ती झुलसी हुई दिखती है।'],
        'mr': ['जुन्या स्ट्रॉबेरी पानांवर अनेक लहान जांभळे ठिपके दिसतात.', 'ठिपक्यांची मध्यभागे तपकिरी होऊन एकत्र येतात व पान करपल्यासारखे दिसते.'],
    },
    'leaf_mold': {
        'en': ['Pale green or yellow patches appear on upper tomato leaf surfaces.', 'Olive-green to brown velvety growth develops on the leaf underside.'],
        'hi': ['टमाटर पत्ती की ऊपरी सतह पर हल्के हरे या पीले चकत्ते दिखते हैं।', 'पत्ती के नीचे जैतूनी-हरे से भूरे मखमली फफूंद की वृद्धि होती है।'],
        'mr': ['टोमॅटो पानांच्या वरच्या बाजूस फिकट हिरवे किंवा पिवळे चट्टे दिसतात.', 'पानांच्या खाली ऑलिव्ह-हिरवी ते तपकिरी मखमली बुरशी वाढते.'],
    },
    'septoria': {
        'en': ['Many small round spots with dark margins and pale centres begin on lower leaves.', 'Tiny black fruiting bodies may be visible and affected leaves yellow and drop.'],
        'hi': ['निचली पत्तियों पर गहरे किनारे और हल्के केंद्र वाले कई छोटे गोल धब्बे बनते हैं।', 'बहुत छोटे काले बिंदु दिख सकते हैं और प्रभावित पत्तियाँ पीली होकर गिरती हैं।'],
        'mr': ['खालच्या पानांवर गडद कडा व फिकट मध्य असलेले अनेक लहान गोल ठिपके दिसतात.', 'अतिशय लहान काळे बिंदू दिसू शकतात आणि बाधित पाने पिवळी पडून गळतात.'],
    },
    'spider_mites': {
        'en': ['Leaves develop fine pale stippling, yellowing, or bronze discoloration.', 'Fine webbing and tiny mites may be visible on leaf undersides.'],
        'hi': ['पत्तियों पर महीन हल्के बिंदु, पीलापन या कांस्य रंग बनता है।', 'पत्ती की निचली सतह पर महीन जाला और छोटे घुन दिख सकते हैं।'],
        'mr': ['पानांवर बारीक फिकट ठिपके, पिवळेपणा किंवा कांस्य रंग दिसतो.', 'पानांच्या खाली बारीक जाळी आणि लहान माइट्स दिसू शकतात.'],
    },
    'target_spot': {
        'en': ['Brown circular lesions with concentric rings appear first on older leaves.', 'Lesions may merge, causing yellowing, blighting, and premature leaf drop.'],
        'hi': ['पुरानी पत्तियों पर गोल छल्लों वाले भूरे धब्बे पहले दिखाई देते हैं।', 'धब्बे मिलकर पीलापन, झुलसा और समय से पहले पत्ती गिरा सकते हैं।'],
        'mr': ['जुन्या पानांवर वर्तुळाकार कडे असलेले तपकिरी ठिपके प्रथम दिसतात.', 'ठिपके एकत्र येऊन पिवळेपणा, करपा आणि अकाली पानगळ होऊ शकते.'],
    },
    'yellow_leaf_curl': {
        'en': ['Young tomato leaves curl upward, become small, and develop yellow margins.', 'Plants become stunted, flower drop increases, and fruit set is reduced.'],
        'hi': ['टमाटर की नई पत्तियाँ ऊपर मुड़ती हैं, छोटी रहती हैं और किनारे पीले होते हैं।', 'पौधा बौना रहता है, फूल अधिक गिरते हैं और फल लगना घटता है।'],
        'mr': ['टोमॅटोची नवीन पाने वर वळतात, लहान राहतात आणि कडा पिवळ्या होतात.', 'झाड खुंटते, फुले जास्त गळतात आणि फळधारणा कमी होते.'],
    },
    'mosaic_virus': {
        'en': ['Leaves show light-and-dark green mosaic mottling and distortion.', 'Plants may be stunted with narrow, curled, or fern-like leaflets.'],
        'hi': ['पत्तियों पर हल्के और गहरे हरे मोज़ेक चकत्ते तथा विकृति दिखती है।', 'पौधे बौने रह सकते हैं और पत्तियाँ संकरी, मुड़ी या फर्न जैसी हो सकती हैं।'],
        'mr': ['पानांवर फिकट व गडद हिरवे मोझॅक चट्टे आणि विकृती दिसते.', 'झाडे खुंटू शकतात व पर्णिका अरुंद, वाकडी किंवा फर्नसारखी होऊ शकतात.'],
    },
    'fallback': {
        'en': ['Look for spots, discoloration, distortion, wilting, or tissue death that matches the detected condition.', 'Inspect both sides of several leaves and compare affected and healthy plants.'],
        'hi': ['पहचानी गई स्थिति से मेल खाते धब्बे, रंग बदलना, विकृति, मुरझाना या ऊतक सूखना देखें।', 'कई पत्तियों की दोनों सतहें देखें और प्रभावित व स्वस्थ पौधों की तुलना करें।'],
        'mr': ['ओळखलेल्या स्थितीशी जुळणारे ठिपके, रंगबदल, विकृती, कोमेजणे किंवा ऊतक सुकणे तपासा.', 'अनेक पानांच्या दोन्ही बाजू तपासा आणि बाधित व निरोगी झाडांची तुलना करा.'],
    },
}


ETIOLOGY_TEXT = {
    'fungal': {
        'description': {
            'en': 'The image pattern is consistent with a fungal or fungus-like leaf disease. Confirm it from several leaves before treatment.',
            'hi': 'चित्र का पैटर्न फफूंद या फफूंद-जैसे पत्ती रोग से मेल खाता है। उपचार से पहले कई पत्तियों पर इसकी पुष्टि करें।',
            'mr': 'चित्रातील नमुना बुरशीजन्य किंवा बुरशीसदृश पानरोगाशी जुळतो. उपचारापूर्वी अनेक पानांवर खात्री करा.',
        },
        'causes': {
            'en': ['Disease-producing spores survive on infected plants, debris, seed, or alternate hosts.', 'Leaf wetness, humidity, dense foliage, and splashing water often favour spread.'],
            'hi': ['रोगजनक बीजाणु संक्रमित पौधों, अवशेषों, बीज या वैकल्पिक पोषक पर जीवित रह सकते हैं।', 'पत्ती का लंबे समय तक गीला रहना, नमी, घनी बढ़वार और पानी के छींटे प्रसार बढ़ाते हैं।'],
            'mr': ['रोगकारक बीजाणू बाधित झाडे, अवशेष, बियाणे किंवा पर्यायी यजमानावर टिकू शकतात.', 'पाने ओली राहणे, आर्द्रता, दाट वाढ आणि पाण्याचे शिंतोडे प्रसारास अनुकूल ठरतात.'],
        },
    },
    'bacterial': {
        'description': {
            'en': 'The image pattern is consistent with bacterial spot. Fertilizer cannot eliminate the bacteria.',
            'hi': 'चित्र का पैटर्न जीवाणु धब्बा रोग से मेल खाता है। उर्वरक जीवाणुओं को समाप्त नहीं कर सकता।',
            'mr': 'चित्रातील नमुना जिवाणूजन्य ठिपके रोगाशी जुळतो. खत जिवाणू नष्ट करू शकत नाही.',
        },
        'causes': {
            'en': ['Bacteria can arrive on infected seed or transplants and survive in crop debris.', 'Rain splash, overhead irrigation, wet handling, and contaminated tools spread infection.'],
            'hi': ['जीवाणु संक्रमित बीज या पौध से आ सकते हैं और फसल अवशेषों में जीवित रह सकते हैं।', 'बारिश के छींटे, ऊपर से सिंचाई, गीले पौधों को छूना और दूषित औजार रोग फैलाते हैं।'],
            'mr': ['जिवाणू बाधित बियाणे किंवा रोपांतून येऊ शकतात व पीक अवशेषांत टिकतात.', 'पावसाचे शिंतोडे, वरून सिंचन, ओली झाडे हाताळणे आणि दूषित साधने रोग पसरवतात.'],
        },
    },
    'viral': {
        'description': {
            'en': 'The image pattern is consistent with a plant virus. Fertilizer does not cure an infected plant.',
            'hi': 'चित्र का पैटर्न पौध विषाणु से मेल खाता है। उर्वरक संक्रमित पौधे को ठीक नहीं करता।',
            'mr': 'चित्रातील नमुना वनस्पती विषाणूशी जुळतो. खत बाधित झाड बरे करत नाही.',
        },
        'causes': {
            'en': ['Viruses spread through infected planting material, sap-feeding insect vectors, or contaminated hands and tools.', 'Once a plant is systemically infected, nutrition cannot remove the virus.'],
            'hi': ['विषाणु संक्रमित रोप सामग्री, रस चूसने वाले कीट या दूषित हाथ और औजारों से फैलते हैं।', 'पौधे में पूरे तंत्र का संक्रमण होने पर पोषण विषाणु को नहीं हटा सकता।'],
            'mr': ['विषाणू बाधित लागवड साहित्य, रसशोषक कीटक किंवा दूषित हात व साधनांमधून पसरतात.', 'झाडात सर्वांगीण संसर्ग झाल्यानंतर पोषण विषाणू दूर करू शकत नाही.'],
        },
    },
    'mite': {
        'description': {
            'en': 'The pattern is consistent with feeding injury from two-spotted spider mites, not a nutrient disease.',
            'hi': 'पैटर्न दो-धब्बेदार मकड़ी घुन के खाने से हुई क्षति से मेल खाता है, पोषक रोग से नहीं।',
            'mr': 'हा नमुना दोन ठिपक्यांच्या कोळी माइटच्या रसशोषणामुळे झालेल्या इजेशी जुळतो, पोषण रोगाशी नाही.',
        },
        'causes': {
            'en': ['Mites multiply quickly during hot, dry, dusty conditions and plant water stress.', 'They spread between touching plants, equipment, clothing, and infested transplants.'],
            'hi': ['गर्म, सूखी, धूलभरी स्थिति और पौधे में पानी की कमी के दौरान घुन तेजी से बढ़ते हैं।', 'वे छूते पौधों, उपकरण, कपड़ों और संक्रमित पौध से फैलते हैं।'],
            'mr': ['उष्ण, कोरडी, धुळीची परिस्थिती आणि पाण्याचा ताण असताना माइट्स वेगाने वाढतात.', 'स्पर्श करणारी झाडे, उपकरणे, कपडे आणि बाधित रोपांतून त्यांचा प्रसार होतो.'],
        },
    },
    'hlb': {
        'description': {
            'en': 'Citrus greening (HLB) is a serious bacterial disease of citrus. Nutrition may support tree productivity, but it cannot cure HLB.',
            'hi': 'साइट्रस ग्रीनिंग (HLB) नींबूवर्गीय फसलों का गंभीर जीवाणु रोग है। पोषण पेड़ की उत्पादकता में सहायता कर सकता है, पर HLB को ठीक नहीं करता।',
            'mr': 'सिट्रस ग्रीनिंग (HLB) हा लिंबूवर्गीय पिकांचा गंभीर जिवाणूजन्य रोग आहे. पोषण झाडाची उत्पादकता टिकवू शकते, पण HLB बरा करत नाही.',
        },
        'causes': {
            'en': ['HLB-associated bacteria are spread primarily by the Asian citrus psyllid and infected propagation material.', 'The bacteria disrupt phloem movement, weakening roots, shoots, and fruit development.'],
            'hi': ['HLB से जुड़े जीवाणु मुख्यतः एशियाई साइट्रस सिल्ला और संक्रमित प्रवर्धन सामग्री से फैलते हैं।', 'जीवाणु फ्लोएम परिवहन बाधित करते हैं, जिससे जड़, टहनी और फल विकास कमजोर होता है।'],
            'mr': ['HLB संबंधित जिवाणू प्रामुख्याने आशियाई सिट्रस सायला आणि बाधित कलम साहित्यामुळे पसरतात.', 'जिवाणू अन्नवाहिन्यांतील वहन बिघडवतात, त्यामुळे मुळे, कोंब आणि फळविकास कमजोर होतो.'],
        },
    },
    'healthy': {
        'description': {
            'en': 'The model did not find a supported disease pattern in this image. Continue monitoring because one image cannot rule out every problem.',
            'hi': 'मॉडल को इस चित्र में समर्थित रोग पैटर्न नहीं मिला। एक चित्र हर समस्या को नकार नहीं सकता, इसलिए निगरानी जारी रखें।',
            'mr': 'मॉडेलला या चित्रात समर्थित रोगाचा नमुना आढळला नाही. एक चित्र सर्व समस्या नाकारू शकत नाही, म्हणून निरीक्षण सुरू ठेवा.',
        },
        'causes': {
            'en': ['No supported disease cause was identified from this image.', 'If symptoms persist, check irrigation, roots, soil pH, pests, and nutrient status.'],
            'hi': ['इस चित्र से कोई समर्थित रोग कारण नहीं पहचाना गया।', 'लक्षण बने रहें तो सिंचाई, जड़, मिट्टी pH, कीट और पोषक स्थिति जाँचें।'],
            'mr': ['या चित्रातून कोणतेही समर्थित रोगकारण ओळखले गेले नाही.', 'लक्षणे टिकल्यास सिंचन, मुळे, मातीचा pH, कीड आणि पोषण स्थिती तपासा.'],
        },
    },
}


NUTRITION_TEXT = {
    'none': {
        'deficiency': {
            'en': 'This disease prediction is not evidence of a nutrient deficiency. Do not add fertilizer from the image result alone.',
            'hi': 'यह रोग अनुमान पोषक कमी का प्रमाण नहीं है। केवल चित्र परिणाम के आधार पर उर्वरक न डालें।',
            'mr': 'हा रोग अंदाज पोषण कमतरतेचा पुरावा नाही. केवळ चित्राच्या निकालावरून खत देऊ नका.',
        },
        'application': {
            'en': 'Continue the normal crop nutrition plan. Use a soil or tissue test before correcting a suspected deficiency.',
            'hi': 'सामान्य फसल पोषण योजना जारी रखें। संदिग्ध कमी सुधारने से पहले मिट्टी या ऊतक जाँच कराएँ।',
            'mr': 'नेहमीची पीक पोषण योजना सुरू ठेवा. संशयित कमतरता दुरुस्त करण्यापूर्वी माती किंवा पान तपासणी करा.',
        },
        'status': 'conditional',
        'fertilizers': ['soil_tested_plan'],
    },
    'avoid_excess_n': {
        'deficiency': {
            'en': 'No deficiency is diagnosed. Excess nitrogen can create lush, tender growth that is more vulnerable to powdery mildew or mite pressure.',
            'hi': 'किसी कमी का निदान नहीं हुआ। अधिक नाइट्रोजन कोमल घनी वृद्धि बनाता है, जो चूर्णिल आसिता या घुन दबाव के प्रति अधिक संवेदनशील हो सकती है।',
            'mr': 'कोणतीही कमतरता निदान झालेली नाही. जास्त नत्रामुळे कोवळी दाट वाढ होते, जी भुरी किंवा माइट्ससाठी अधिक संवेदनशील ठरू शकते.',
        },
        'application': {
            'en': 'Avoid extra nitrogen feeding. Resume only the soil-test-based crop rate after reviewing plant growth and irrigation.',
            'hi': 'अतिरिक्त नाइट्रोजन देना रोकें। पौध वृद्धि और सिंचाई की समीक्षा के बाद मिट्टी जाँच आधारित सामान्य मात्रा ही दें।',
            'mr': 'अतिरिक्त नत्र देणे टाळा. झाडाची वाढ व सिंचन तपासल्यानंतर माती परीक्षणानुसार नेहमीची मात्रा द्या.',
        },
        'status': 'conditional',
        'fertilizers': ['soil_tested_plan'],
    },
    'balanced_npk': {
        'deficiency': {
            'en': 'Early blight can be more damaging on stressed or poorly nourished plants, but the image does not identify which nutrient is low.',
            'hi': 'तनावग्रस्त या कमजोर पोषण वाले पौधों में अगेती झुलसा अधिक नुकसान कर सकता है, लेकिन चित्र यह नहीं बताता कि कौन-सा पोषक कम है।',
            'mr': 'ताणलेल्या किंवा कमी पोषण असलेल्या झाडांवर लवकर करपा अधिक नुकसान करू शकतो, पण चित्रातून कोणता पोषक घटक कमी आहे हे समजत नाही.',
        },
        'application': {
            'en': 'Use a soil test and the local crop schedule to select the NPK grade and rate. Apply to soil at the advised crop stage; do not spray granular fertilizer on diseased leaves.',
            'hi': 'NPK ग्रेड और मात्रा चुनने के लिए मिट्टी जाँच और स्थानीय फसल कार्यक्रम अपनाएँ। सुझाए चरण पर मिट्टी में दें; रोगग्रस्त पत्तियों पर दानेदार उर्वरक न छिड़कें।',
            'mr': 'NPK ग्रेड व मात्रा निवडण्यासाठी माती परीक्षण आणि स्थानिक पीक वेळापत्रक वापरा. सुचवलेल्या अवस्थेत मातीत द्या; रोगट पानांवर दाणेदार खत फवारू नका.',
        },
        'status': 'conditional',
        'fertilizers': ['balanced_npk'],
    },
    'hlb_support': {
        'deficiency': {
            'en': 'HLB blotchy mottling can resemble zinc, iron, or manganese deficiency. Compare symptom symmetry and confirm with leaf and soil analysis.',
            'hi': 'HLB के चकत्ते जिंक, आयरन या मैंगनीज की कमी जैसे दिख सकते हैं। लक्षणों की समरूपता देखें और पत्ती व मिट्टी जाँच से पुष्टि करें।',
            'mr': 'HLB चे चट्टे झिंक, लोह किंवा मॅंगनीज कमतरतेसारखे दिसू शकतात. लक्षणांची सममिती तपासा आणि पान व माती परीक्षणाने खात्री करा.',
        },
        'application': {
            'en': 'Do not change the citrus fertilizer program without leaf and soil analysis. Correct only confirmed deficiencies, preferably through small split applications under local citrus guidance.',
            'hi': 'पत्ती और मिट्टी जाँच के बिना साइट्रस उर्वरक कार्यक्रम न बदलें। केवल पुष्ट कमी को स्थानीय सलाह के अनुसार छोटी विभाजित मात्राओं में सुधारें।',
            'mr': 'पान व माती परीक्षणाशिवाय सिट्रस खत कार्यक्रम बदलू नका. खात्री झालेली कमतरता स्थानिक सल्ल्यानुसार लहान विभागलेल्या मात्रांत दुरुस्त करा.',
        },
        'status': 'conditional',
        'fertilizers': ['zinc_tested'],
    },
    'healthy': {
        'deficiency': {
            'en': 'No nutrient deficiency can be confirmed from a healthy classification. Leaf colour alone is not a soil test.',
            'hi': 'स्वस्थ वर्गीकरण से किसी पोषक कमी की पुष्टि नहीं होती। केवल पत्ती का रंग मिट्टी जाँच नहीं है।',
            'mr': 'निरोगी वर्गीकरणातून कोणत्याही पोषण कमतरतेची खात्री होत नाही. केवळ पानांचा रंग म्हणजे माती परीक्षण नाही.',
        },
        'application': {
            'en': 'Follow the crop calendar and soil-test recommendation; do not apply an extra product because of this image result.',
            'hi': 'फसल कैलेंडर और मिट्टी जाँच की सलाह मानें; इस चित्र परिणाम के कारण अतिरिक्त उत्पाद न डालें।',
            'mr': 'पीक दिनदर्शिका आणि माती परीक्षणाचा सल्ला पाळा; या चित्र निकालामुळे अतिरिक्त उत्पादन वापरू नका.',
        },
        'status': 'conditional',
        'fertilizers': ['soil_tested_plan'],
    },
}


FERTILIZER_TEXT = {
    'soil_tested_plan': {
        'imageKey': 'npk',
        'name': {
            'en': 'Soil-test guided crop fertilizer',
            'hi': 'मिट्टी-जाँच आधारित फसल उर्वरक',
            'mr': 'माती परीक्षणावर आधारित पीक खत',
        },
        'type': {
            'en': 'Conditional nutrition support — not a disease treatment',
            'hi': 'सशर्त पोषण सहायता — रोग का उपचार नहीं',
            'mr': 'अटींसह पोषण सहाय्य — रोगावरील उपचार नाही',
        },
        'nutrients': {
            'en': 'Only N, P, K or micronutrients confirmed by soil/leaf testing',
            'hi': 'केवल मिट्टी/पत्ती जाँच से पुष्ट N, P, K या सूक्ष्म पोषक तत्व',
            'mr': 'फक्त माती/पान तपासणीत सिद्ध झालेले N, P, K किंवा सूक्ष्म अन्नद्रव्ये',
        },
        'why': {
            'en': 'Maintaining the crop’s confirmed nutrient requirement supports normal growth and recovery, but fertilizer does not cure this disease.',
            'hi': 'फसल की पुष्ट पोषण आवश्यकता पूरी करने से सामान्य वृद्धि और सुधार में सहायता मिलती है, लेकिन उर्वरक इस रोग को ठीक नहीं करता।',
            'mr': 'पिकाची सिद्ध पोषण गरज पूर्ण केल्याने सामान्य वाढ व पुनर्बलनास मदत होते; मात्र खत हा रोग बरा करत नाही.',
        },
        'application': {
            'en': 'Continue only the crop-specific schedule based on a soil test and local advice. Do not add extra fertilizer from the image result alone.',
            'hi': 'मिट्टी जाँच और स्थानीय सलाह पर आधारित फसल-विशिष्ट कार्यक्रम ही जारी रखें। केवल चित्र परिणाम के कारण अतिरिक्त उर्वरक न दें।',
            'mr': 'माती परीक्षण व स्थानिक सल्ल्यानुसार पीक-विशिष्ट कार्यक्रमच सुरू ठेवा. केवळ चित्र निकालामुळे अतिरिक्त खत देऊ नका.',
        },
    },
    'balanced_npk': {
        'imageKey': 'npk',
        'name': {'en': 'Balanced NPK fertilizer', 'hi': 'संतुलित NPK उर्वरक', 'mr': 'संतुलित NPK खत'},
        'type': {'en': 'Compound fertilizer — conditional', 'hi': 'मिश्रित उर्वरक — सशर्त', 'mr': 'संयुक्त खत — अटींसह'},
        'nutrients': {'en': 'Nitrogen, phosphorus and potassium', 'hi': 'नाइट्रोजन, फॉस्फोरस और पोटैशियम', 'mr': 'नत्र, स्फुरद आणि पालाश'},
        'why': {
            'en': 'Correcting a confirmed N, P, or K shortage supports recovery and normal growth; it does not treat early blight.',
            'hi': 'पुष्ट N, P या K की कमी सुधारना पौधे की सामान्य वृद्धि और पुनर्प्राप्ति में सहायक है; यह अगेती झुलसा का उपचार नहीं है।',
            'mr': 'खात्री झालेली N, P किंवा K कमतरता दुरुस्त केल्याने सामान्य वाढ व पुनर्बलनास मदत होते; हे लवकर करप्याचे उपचार नाही.',
        },
        'application': {
            'en': 'Select the grade and dose from soil-test and local crop recommendations. Apply to the root-zone soil at the correct crop stage.',
            'hi': 'मिट्टी जाँच और स्थानीय फसल सलाह से ग्रेड व मात्रा चुनें। सही फसल अवस्था में जड़ क्षेत्र की मिट्टी में दें।',
            'mr': 'माती परीक्षण व स्थानिक पीक सल्ल्यानुसार ग्रेड व मात्रा निवडा. योग्य पीक अवस्थेत मुळांच्या भागातील मातीत द्या.',
        },
    },
    'zinc_tested': {
        'imageKey': 'zinc',
        'name': {'en': 'Zinc sulphate', 'hi': 'जिंक सल्फेट', 'mr': 'झिंक सल्फेट'},
        'type': {'en': 'Micronutrient — only for confirmed deficiency', 'hi': 'सूक्ष्म पोषक — केवल पुष्ट कमी के लिए', 'mr': 'सूक्ष्म अन्नद्रव्य — फक्त खात्री झालेल्या कमतरतेसाठी'},
        'nutrients': {'en': 'Zinc and sulphur', 'hi': 'जिंक और सल्फर', 'mr': 'झिंक आणि गंधक'},
        'why': {
            'en': 'It can correct confirmed zinc deficiency that may resemble HLB symptoms, but it cannot remove HLB bacteria.',
            'hi': 'यह पुष्ट जिंक कमी को सुधार सकता है, जो HLB जैसी दिख सकती है, लेकिन HLB जीवाणु को समाप्त नहीं करता।',
            'mr': 'हे खात्री झालेली झिंक कमतरता दुरुस्त करू शकते, जी HLB सारखी दिसू शकते; पण HLB जिवाणू नष्ट करत नाही.',
        },
        'application': {
            'en': 'Apply only after leaf/soil testing and according to the product label and local citrus specialist. Avoid untested high-dose foliar use.',
            'hi': 'पत्ती/मिट्टी जाँच के बाद ही उत्पाद लेबल और स्थानीय साइट्रस विशेषज्ञ के अनुसार दें। बिना जाँच अधिक मात्रा का पर्णीय उपयोग न करें।',
            'mr': 'पान/माती परीक्षणानंतरच उत्पादन लेबल व स्थानिक सिट्रस तज्ज्ञांच्या सल्ल्यानुसार द्या. तपासणीशिवाय जास्त मात्रेची पर्णीय फवारणी टाळा.',
        },
    },
}


FERTILIZER_DETAIL_TEXT = {
    'soil_tested_plan': {
        'dosage': {
            'en': 'Only the crop- and soil-test-based dose shown on the selected product label.',
            'hi': 'केवल चुने हुए उत्पाद के लेबल पर दी गई फसल और मिट्टी-जाँच आधारित मात्रा।',
            'mr': 'निवडलेल्या उत्पादनाच्या लेबलवरील पीक व माती परीक्षणावर आधारित मात्राच.',
        },
        'precautions': {
            'en': 'Do not add fertilizer from an image result alone. Avoid applying to drought-, heat-, or disease-stressed plants without local advice.',
            'hi': 'केवल चित्र परिणाम के आधार पर उर्वरक न दें। स्थानीय सलाह के बिना सूखे, गर्मी या रोग से तनावग्रस्त पौधों पर उपयोग न करें।',
            'mr': 'केवळ चित्र निकालावरून खत देऊ नका. स्थानिक सल्ल्याशिवाय दुष्काळ, उष्णता किंवा रोगामुळे ताणलेल्या पिकावर वापरू नका.',
        },
    },
    'balanced_npk': {
        'dosage': {
            'en': 'Use only the NPK grade and rate confirmed by a soil test and the local crop recommendation.',
            'hi': 'केवल मिट्टी जाँच और स्थानीय फसल सलाह से पुष्ट NPK ग्रेड और मात्रा का उपयोग करें।',
            'mr': 'माती परीक्षण व स्थानिक पीक सल्ल्यानुसार ठरलेला NPK ग्रेड आणि मात्राच वापरा.',
        },
        'precautions': {
            'en': 'NPK does not cure early blight. Do not place concentrated granules against the stem or spray granular fertilizer on affected leaves.',
            'hi': 'NPK अगेती झुलसा को ठीक नहीं करता। सांद्र दानों को तने से सटाकर न रखें और रोगग्रस्त पत्तियों पर दानेदार उर्वरक न छिड़कें।',
            'mr': 'NPK लवकर करपा बरा करत नाही. दाणेदार खत खोडाला चिकटवू नका किंवा रोगट पानांवर फवारू नका.',
        },
    },
    'zinc_tested': {
        'dosage': {
            'en': 'Use the product-label dose only after a leaf or soil test confirms zinc deficiency.',
            'hi': 'पत्ती या मिट्टी जाँच में जिंक की कमी पुष्ट होने के बाद ही उत्पाद-लेबल की मात्रा उपयोग करें।',
            'mr': 'पान किंवा माती परीक्षणात झिंकची कमतरता सिद्ध झाल्यानंतरच उत्पादन लेबलवरील मात्रा वापरा.',
        },
        'precautions': {
            'en': 'Zinc sulphate does not remove HLB bacteria. Avoid untested high-dose foliar sprays and do not mix products unless the labels allow it.',
            'hi': 'जिंक सल्फेट HLB जीवाणु को समाप्त नहीं करता। बिना जाँच अधिक मात्रा में पर्णीय छिड़काव न करें और लेबल अनुमति के बिना उत्पाद न मिलाएँ।',
            'mr': 'झिंक सल्फेट HLB जिवाणू नष्ट करत नाही. तपासणीशिवाय जास्त मात्रेची पर्णीय फवारणी करू नका आणि लेबल परवानगीशिवाय उत्पादने मिसळू नका.',
        },
    },
}


TREATMENT_NOTICE = {
    'diseased': {
        'en': 'Important: fertilizer is nutritional support only. It does not cure fungal, bacterial, viral, or mite damage.',
        'hi': 'महत्वपूर्ण: उर्वरक केवल पोषण सहायता है। यह फफूंद, जीवाणु, विषाणु या घुन क्षति का उपचार नहीं करता।',
        'mr': 'महत्त्वाचे: खत हे केवळ पोषण सहाय्य आहे. ते बुरशी, जिवाणू, विषाणू किंवा माइट्सची हानी बरी करत नाही.',
    },
    'healthy': {
        'en': 'No disease treatment or extra fertilizer is indicated by this image result.',
        'hi': 'इस चित्र परिणाम से किसी रोग उपचार या अतिरिक्त उर्वरक की आवश्यकता सिद्ध नहीं होती।',
        'mr': 'या चित्र निकालावरून रोग उपचार किंवा अतिरिक्त खताची गरज दिसत नाही.',
    },
}


def _nutrition_profile(raw_label, healthy):
    if healthy:
        return 'healthy'
    if raw_label == 'Orange___Haunglongbing_(Citrus_greening)':
        return 'hlb_support'
    if raw_label in {'Potato___Early_blight', 'Tomato___Early_blight'}:
        return 'balanced_npk'
    if raw_label in {
        'Cherry_(including_sour)___Powdery_mildew',
        'Squash___Powdery_mildew',
        'Tomato___Spider_mites Two-spotted_spider_mite',
    }:
        return 'avoid_excess_n'
    return 'none'


def build_disease_guidance(raw_label, language='en'):
    """Return API-ready disease facts and conditional nutrition guidance."""
    crop_key, _, condition = raw_label.partition('___')
    crop_name = crop_key.replace('_', ' ').strip()
    healthy = condition.lower() == 'healthy'
    etiology = 'healthy' if healthy else ETIOLOGY_BY_LABEL.get(raw_label, 'fungal')
    symptom_key = 'healthy' if healthy else SYMPTOM_PROFILE_BY_LABEL.get(raw_label, 'fallback')
    nutrition_key = _nutrition_profile(raw_label, healthy)
    nutrition = NUTRITION_TEXT[nutrition_key]

    fertilizers = []
    for fertilizer_key in nutrition['fertilizers']:
        item = FERTILIZER_TEXT[fertilizer_key]
        details = FERTILIZER_DETAIL_TEXT[fertilizer_key]
        why = _localized(item['why'], language)
        application = _localized(item['application'], language)
        fertilizers.append({
            'detailKey': fertilizer_key,
            'imageKey': item['imageKey'],
            'name': _localized(item['name'], language),
            'type': _localized(item['type'], language),
            'nutrients': _localized(item['nutrients'], language),
            'suitableCrops': crop_name,
            'dosage': _localized(details['dosage'], language),
            'why': why,
            'benefits': why,
            'application': application,
            'usageInstructions': application,
            'precautions': _localized(details['precautions'], language),
        })

    return {
        'description': _localized(ETIOLOGY_TEXT[etiology]['description'], language),
        'symptoms': _localized(SYMPTOM_TEXT[symptom_key], language),
        'causes': _localized(ETIOLOGY_TEXT[etiology]['causes'], language),
        'nutrientDeficiency': _localized(nutrition['deficiency'], language),
        'applicationGuidance': _localized(nutrition['application'], language),
        'nutritionStatus': nutrition['status'],
        'fertilizers': fertilizers,
        'treatmentNotice': _localized(TREATMENT_NOTICE['healthy' if healthy else 'diseased'], language),
    }
