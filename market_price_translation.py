"""Language-aware labels for values published in Marathi by MSAMB."""

import re


CROP_NAMES_EN = {
    'अंजीर': 'Fig', 'अंजीर (सुके)': 'Dried fig', 'अननस': 'Pineapple',
    'अर्वी': 'Taro root', 'अवाकाडो': 'Avocado', 'अस्टर': 'Aster',
    'आंबट चुका': 'Sorrel', 'आईसबर्ग': 'Iceberg lettuce', 'आले': 'Ginger',
    'आले (सुंठ)': 'Dried ginger', 'आवळा': 'Indian gooseberry', 'उडीद': 'Black gram',
    'उडीद डाळ': 'Black gram dal', 'उस': 'Sugarcane', 'एरंडी': 'Castor seed',
    'कडबा': 'Fodder', 'कढिपत्ता': 'Curry leaves', 'करडई (भाजी)': 'Safflower greens',
    'कलिंगड': 'Watermelon', 'कांदा': 'Onion', 'कांदा पात': 'Spring onion',
    'काकडी': 'Cucumber', 'कागडा': 'Kagda', 'काजू': 'Cashew', 'कापूस': 'Cotton',
    'कारली': 'Bitter gourd', 'कार्नेशन': 'Carnation', 'केळी': 'Banana',
    'केळी (कच्ची)': 'Raw banana', 'कैरी': 'Raw mango', 'कोथिंबिर': 'Coriander leaves',
    'कोबी': 'Cabbage', 'कोहळा': 'Ash gourd', 'खरबुज': 'Muskmelon',
    'गलटॅाप': 'Galtop', 'गवार': 'Cluster beans', 'गहू': 'Wheat', 'गाजर': 'Carrot',
    'गुलछडी/निशिगंध': 'Tuberose', 'गुलाब': 'Rose', 'गुळ': 'Jaggery',
    'गोल्डन / डि.जी': 'Golden / DG', 'ग्लॅडीओ': 'Gladiolus', 'घेवडा': 'Hyacinth beans',
    'घोसाळी (भाजी)': 'Ridge gourd', 'चवळी (पाला)': 'Cowpea leaves',
    'चवळी (शेंगा)': 'Cowpea pods', 'चवळी बी': 'Cowpea seed',
    'चाकवत': "Lamb's quarters", 'चाफा': 'Champa', 'चायना कोबी': 'Chinese cabbage',
    'चायनिझ लसूण': 'Chinese garlic', 'चिंच': 'Tamarind', 'चिकु': 'Sapota',
    'जास्वंद': 'Hibiscus', 'जिप्सि': 'Gypsophila', 'जिरे': 'Cumin',
    'ज्वारी': 'Sorghum', 'झुचीनी': 'Zucchini', 'झेंडू': 'Marigold',
    'टरबूज': 'Watermelon', 'टोमॅटो': 'Tomato', 'डबल बी': 'Double beans',
    'डाळींब': 'Pomegranate', 'ड्रॅगन फ्रुट': 'Dragon fruit', 'ढेमसे': 'Round gourd',
    'ढोबळी मिरची (पिवळी)': 'Yellow bell pepper', 'ढोवळी मिरची': 'Bell pepper',
    'तांदुळजा': 'Amaranth greens', 'तांदूळ': 'Rice', 'तील': 'Sesame',
    'तुळजापुरी': 'Tuljapuri', 'तूप': 'Ghee', 'तूर': 'Pigeon pea',
    'तूर डाळ': 'Pigeon pea dal', 'तोंडली': 'Ivy gourd', 'दालचिनी': 'Cinnamon',
    'दुधी भोपळा': 'Bottle gourd', 'दोडका (शिराळी)': 'Sponge gourd',
    'द्राक्ष': 'Grapes', 'धने': 'Coriander seed', 'नवलकोल': 'Knol-khol',
    'नाचणी/ नागली': 'Finger millet', 'नारळ': 'Coconut', 'नासपती': 'Pear',
    'पडवळ': 'Snake gourd', 'पपई': 'Papaya', 'पपई (भाजी)': 'Raw papaya',
    'परवर': 'Pointed gourd', 'पालक': 'Spinach', 'पावटा (भाजी)': 'Flat beans',
    'पिस्ता': 'Pistachio', 'पुदिना': 'Mint', 'पेअर': 'Pear', 'पेरु': 'Guava',
    'पोकचा': 'Pak choi', 'प्लम': 'Plum', 'फणस': 'Jackfruit',
    'फणस (भाजी)': 'Raw jackfruit', 'फरस बी': 'French bean seed',
    'फ्लॉवर': 'Cauliflower', 'बटबटी': 'Yardlong beans', 'बटाटा': 'Potato',
    'बडिशेप': 'Fennel', 'बदाम': 'Almond', 'बाजरी': 'Pearl millet',
    'बिजली': 'Bijli flower', 'बीट': 'Beetroot', 'बेबी कॉर्न': 'Baby corn',
    'बोर': 'Indian jujube', 'ब्रोकोली': 'Broccoli', 'भात - धान': 'Paddy',
    'भुईमुग शेंग (ओली)': 'Fresh groundnut pods', 'भेडी': 'Okra', 'भोपळा': 'Pumpkin',
    'मका': 'Maize', 'मका (कणीस)': 'Corn cob', 'मटार': 'Green peas',
    'मशरुम': 'Mushroom', 'मसूर': 'Lentil', 'मसूर डाळ': 'Lentil dal',
    'मिरची (लाल)': 'Red chilli', 'मिरची (हिरवी)': 'Green chilli', 'मिरे': 'Black pepper',
    'मुळा': 'Radish', 'मूग': 'Green gram', 'मूग डाळ': 'Green gram dal',
    'मेथी बी': 'Fenugreek seed', 'मेथी भाजी': 'Fenugreek leaves', 'मोसंबी': 'Sweet lime',
    'मोहरी': 'Mustard', 'रताळी': 'Sweet potato', 'राजगिरा': 'Amaranth',
    'रेशीम कोष': 'Silk cocoons', 'लसूण': 'Garlic', 'लसूण (सुका)': 'Dry garlic',
    'लिंबू': 'Lemon', 'वांगी': 'Brinjal', 'वाटाणा': 'Peas', 'वाल': 'Field beans',
    'वाल पापडी': 'Field bean pods', 'वाल भाजी': 'Field bean vegetable',
    'वालवड': 'Walwad beans', 'वेलची': 'Cardamom', 'शहाळे': 'Tender coconut',
    'शेंगदाणे': 'Groundnuts', 'शेपू': 'Dill leaves', 'शेवंती': 'Chrysanthemum',
    'शेवगा': 'Drumstick', 'संत्री': 'Orange', 'सफरचंद': 'Apple', 'साखर': 'Sugar',
    'साबुदाणा': 'Sago', 'सिताफळ': 'Custard apple', 'सुपारी': 'Areca nut',
    'सुरण': 'Elephant foot yam', 'सुर्यफुल': 'Sunflower', 'सोयाबिन': 'Soybean',
    'स्ट्रॉबेरी': 'Strawberry', 'हरभरा': 'Chickpea', 'हरभरा डाळ': 'Chickpea dal',
    'हळद/ हळकुंड': 'Turmeric',
}


MARKET_NAMES_EN = {
    'अकलुज': 'Akluj', 'अकोट': 'Akot', 'अकोला': 'Akola', 'अमरावती': 'Amravati',
    'अहिल्यानगर': 'Ahilyanagar', 'आरमोरी': 'Armori', 'करमाळा': 'Karmala',
    'कराड': 'Karad', 'कोल्हापूर': 'Kolhapur', 'गोंदिया': 'Gondia',
    'छत्रपती संभाजीनगर': 'Chhatrapati Sambhajinagar', 'जळगाव': 'Jalgaon',
    'जालना': 'Jalna', 'धाराशिव': 'Dharashiv', 'धुळे': 'Dhule', 'नागपूर': 'Nagpur',
    'नाशिक': 'Nashik', 'पंढरपूर': 'Pandharpur', 'पनवेल': 'Panvel', 'परतूर': 'Partur',
    'पाथरी': 'Pathri', 'पुणे': 'Pune', 'बीड': 'Beed', 'मुंबई': 'Mumbai',
    'रत्नागिरी': 'Ratnagiri', 'लासलगाव': 'Lasalgaon', 'वाशीम': 'Washim',
    'सांगली': 'Sangli', 'सातारा': 'Satara', 'सोलापूर': 'Solapur',
}


VARIETY_NAMES_EN = {
    '---': 'Not specified', '----': 'Not specified', 'आरक्ता': 'Arakta', 'आरपीएन': 'RPN',
    'उन्हाळी': 'Summer', 'एच-४ - मध्यम स्टेपल': 'H-4 - Medium staple',
    'कागदी': 'Kagdi', 'काबुली': 'Kabuli', 'काळा': 'Black', 'कोलम': 'Kolam',
    'गणेश': 'Ganesh', 'घुंगरु': 'Ghungroo', 'चमकी': 'Chamki', 'चाफा': 'Chafa',
    'चिनोर': 'Chinnor', 'जयश्रीराम': 'Jai Shriram', 'ज्वाला': 'Jwala',
    'डिलीशियस -नं. १': 'Delicious - No. 1', 'तळेगाव': 'Talegaon', 'दादर': 'Dadar',
    'नं. १': 'No. 1', 'नं. २': 'No. 2', 'नं. ३': 'No. 3',
    'पांढरा': 'White', 'पांढरी': 'White', 'पिवळा': 'Yellow', 'पिवळी': 'Yellow',
    'बसमती': 'Basmati', 'भगवा': 'Bhagwa', 'भुसावळी': 'Bhusawali', 'मसुरा': 'Masura',
    'महिको': 'Mahyco', 'मालदांडी': 'Maldandi', 'मृदुला': 'Mridula',
    'मोगलाई': 'Moglai', 'मोगली': 'Mogli', 'लवंगी': 'Lavangi', 'लाल': 'Red',
    'लुचाई': 'Luchai', 'लोकल': 'Local', 'वैशाली': 'Vaishali', 'शरबती': 'Sharbati',
    'शाळू': 'Shalu', 'सफेद गंगा': 'Safed Ganga', 'सिमला -नं. १': 'Shimla - No. 1',
    'सुवर्णा': 'Suvarna', 'हायब्रीड': 'Hybrid', 'हिरवा': 'Green', 'हिरवी': 'Green',
    '१००१': '1001', '१४७': '147', '२१८९': '2189',
}


UNIT_NAMES = {
    'en': {'क्विंटल': 'Quintal', 'नग': 'Number'},
    'hi': {'क्विंटल': 'क्विंटल', 'नग': 'नग'},
}


CROP_NAMES_HI_BY_EN = {
    'Almond': 'बादाम', 'Amaranth': 'राजगीरा', 'Amaranth greens': 'चौलाई साग',
    'Apple': 'सेब', 'Areca nut': 'सुपारी', 'Ash gourd': 'पेठा',
    'Aster': 'एस्टर फूल', 'Avocado': 'एवोकाडो', 'Baby corn': 'बेबी कॉर्न',
    'Banana': 'केला', 'Beetroot': 'चुकंदर', 'Bell pepper': 'शिमला मिर्च',
    'Bijli flower': 'बिजली फूल', 'Bitter gourd': 'करेला', 'Black gram': 'उड़द',
    'Black gram dal': 'उड़द दाल', 'Black pepper': 'काली मिर्च',
    'Bottle gourd': 'लौकी', 'Brinjal': 'बैंगन', 'Broccoli': 'ब्रोकोली',
    'Cabbage': 'पत्तागोभी', 'Cardamom': 'इलायची', 'Carnation': 'कार्नेशन फूल',
    'Carrot': 'गाजर', 'Cashew': 'काजू', 'Castor seed': 'अरंडी बीज',
    'Cauliflower': 'फूलगोभी', 'Champa': 'चंपा फूल', 'Chickpea': 'चना',
    'Chickpea dal': 'चना दाल', 'Chinese cabbage': 'चीनी पत्तागोभी',
    'Chinese garlic': 'चीनी लहसुन', 'Chrysanthemum': 'गुलदाउदी',
    'Cinnamon': 'दालचीनी', 'Cluster beans': 'ग्वार फली', 'Coconut': 'नारियल',
    'Coriander leaves': 'हरा धनिया', 'Coriander seed': 'धनिया बीज',
    'Corn cob': 'मक्का भुट्टा', 'Cotton': 'कपास', 'Cowpea leaves': 'लोबिया साग',
    'Cowpea pods': 'लोबिया फली', 'Cowpea seed': 'लोबिया बीज',
    'Cucumber': 'खीरा', 'Cumin': 'जीरा', 'Curry leaves': 'करी पत्ता',
    'Custard apple': 'शरीफा', 'Dill leaves': 'सोआ साग', 'Double beans': 'डबल बीन्स',
    'Dragon fruit': 'ड्रैगन फ्रूट', 'Dried fig': 'सूखा अंजीर',
    'Dried ginger': 'सोंठ', 'Drumstick': 'सहजन', 'Dry garlic': 'सूखा लहसुन',
    'Elephant foot yam': 'जिमीकंद', 'Fennel': 'सौंफ',
    'Fenugreek leaves': 'मेथी साग', 'Fenugreek seed': 'मेथी दाना',
    'Field bean pods': 'सेम फली', 'Field bean vegetable': 'सेम सब्जी',
    'Field beans': 'सेम बीज', 'Fig': 'अंजीर', 'Finger millet': 'रागी',
    'Flat beans': 'चपटी सेम', 'Fodder': 'चारा', 'French bean seed': 'फ्रेंच बीन्स बीज',
    'Fresh groundnut pods': 'ताज़ी मूंगफली फली', 'Galtop': 'गालटॉप',
    'Garlic': 'लहसुन', 'Ghee': 'घी', 'Ginger': 'अदरक',
    'Gladiolus': 'ग्लैडियोलस फूल', 'Golden / DG': 'गोल्डन / डीजी',
    'Grapes': 'अंगूर', 'Green chilli': 'हरी मिर्च', 'Green gram': 'मूंग',
    'Green gram dal': 'मूंग दाल', 'Green peas': 'हरी मटर',
    'Groundnuts': 'मूंगफली', 'Guava': 'अमरूद', 'Gypsophila': 'जिप्सोफिला फूल',
    'Hibiscus': 'गुड़हल', 'Hyacinth beans': 'सेम', 'Iceberg lettuce': 'आइसबर्ग सलाद पत्ता',
    'Indian gooseberry': 'आंवला', 'Indian jujube': 'बेर', 'Ivy gourd': 'कुंदरू',
    'Jackfruit': 'कटहल', 'Jaggery': 'गुड़', 'Kagda': 'कागड़ा',
    'Knol-khol': 'गांठगोभी', "Lamb's quarters": 'बथुआ', 'Lemon': 'नींबू',
    'Lentil': 'मसूर', 'Lentil dal': 'मसूर दाल', 'Maize': 'मक्का',
    'Marigold': 'गेंदा', 'Mint': 'पुदीना', 'Mushroom': 'मशरूम',
    'Muskmelon': 'खरबूजा', 'Mustard': 'सरसों', 'Okra': 'भिंडी',
    'Onion': 'प्याज', 'Orange': 'संतरा', 'Paddy': 'धान',
    'Pak choi': 'पाक चोई', 'Papaya': 'पपीता', 'Pear': 'नाशपाती',
    'Pearl millet': 'बाजरा', 'Peas': 'मटर', 'Pigeon pea': 'अरहर',
    'Pigeon pea dal': 'अरहर दाल', 'Pineapple': 'अनानास', 'Pistachio': 'पिस्ता',
    'Plum': 'आलूबुखारा', 'Pointed gourd': 'परवल', 'Pomegranate': 'अनार',
    'Potato': 'आलू', 'Pumpkin': 'कद्दू', 'Radish': 'मूली',
    'Raw banana': 'कच्चा केला', 'Raw jackfruit': 'कच्चा कटहल',
    'Raw mango': 'कच्चा आम', 'Raw papaya': 'कच्चा पपीता',
    'Red chilli': 'लाल मिर्च', 'Rice': 'चावल', 'Ridge gourd': 'तुरई',
    'Rose': 'गुलाब', 'Round gourd': 'टिंडा', 'Safflower greens': 'कुसुम साग',
    'Sago': 'साबूदाना', 'Sapota': 'चीकू', 'Sesame': 'तिल',
    'Silk cocoons': 'रेशम कोया', 'Snake gourd': 'चिचिंडा', 'Sorghum': 'ज्वार',
    'Sorrel': 'खट्टी भाजी', 'Soybean': 'सोयाबीन', 'Spinach': 'पालक',
    'Sponge gourd': 'नेनुआ', 'Spring onion': 'हरा प्याज',
    'Strawberry': 'स्ट्रॉबेरी', 'Sugar': 'चीनी', 'Sugarcane': 'गन्ना',
    'Sunflower': 'सूरजमुखी', 'Sweet lime': 'मौसंबी', 'Sweet potato': 'शकरकंद',
    'Tamarind': 'इमली', 'Taro root': 'अरबी', 'Tender coconut': 'कच्चा नारियल',
    'Tomato': 'टमाटर', 'Tuberose': 'रजनीगंधा', 'Tuljapuri': 'तुलजापुरी',
    'Turmeric': 'हल्दी', 'Walwad beans': 'वालवड सेम', 'Watermelon': 'तरबूज',
    'Wheat': 'गेहूँ', 'Yardlong beans': 'बरबटी',
    'Yellow bell pepper': 'पीली शिमला मिर्च', 'Zucchini': 'जुकीनी',
}


VARIETY_NAMES_HI_BY_EN = {
    '1001': '1001', '147': '147', '2189': '2189', 'Arakta': 'अरक्ता',
    'Basmati': 'बासमती', 'Bhagwa': 'भगवा', 'Bhusawali': 'भुसावली',
    'Black': 'काला', 'Chafa': 'चाफा', 'Chamki': 'चमकी', 'Chinnor': 'चिन्नौर',
    'Dadar': 'दादर', 'Delicious - No. 1': 'डिलिशियस - नं. 1', 'Ganesh': 'गणेश',
    'Ghungroo': 'घुंघरू', 'Green': 'हरा', 'H-4 - Medium staple': 'एच-4 - मध्यम रेशा',
    'Hybrid': 'संकर', 'Jai Shriram': 'जय श्रीराम', 'Jwala': 'ज्वाला',
    'Kabuli': 'काबुली', 'Kagdi': 'कागदी', 'Kolam': 'कोलम', 'Lavangi': 'लवंगी',
    'Local': 'स्थानीय', 'Luchai': 'लुचाई', 'Mahyco': 'माहिको',
    'Maldandi': 'मालदांडी', 'Masura': 'मसूरा', 'Moglai': 'मुगलाई',
    'Mogli': 'मोगली', 'Mridula': 'मृदुला', 'No. 1': 'नं. 1', 'No. 2': 'नं. 2',
    'No. 3': 'नं. 3', 'Not specified': 'उल्लेखित नहीं', 'RPN': 'आरपीएन',
    'Red': 'लाल', 'Safed Ganga': 'सफेद गंगा', 'Shalu': 'शालू',
    'Sharbati': 'शरबती', 'Shimla - No. 1': 'शिमला - नं. 1',
    'Summer': 'ग्रीष्म', 'Suvarna': 'सुवर्णा', 'Talegaon': 'तलेगाँव',
    'Vaishali': 'वैशाली', 'White': 'सफेद', 'Yellow': 'पीला',
}


DEVANAGARI_DIGITS = str.maketrans('०१२३४५६७८९', '0123456789')
INDEPENDENT_VOWELS = {
    'अ': 'a', 'आ': 'aa', 'इ': 'i', 'ई': 'ee', 'उ': 'u', 'ऊ': 'oo',
    'ऋ': 'ri', 'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au',
}
CONSONANTS = {
    'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'n', 'च': 'ch', 'छ': 'chh',
    'ज': 'j', 'झ': 'jh', 'ञ': 'n', 'ट': 't', 'ठ': 'th', 'ड': 'd', 'ढ': 'dh',
    'ण': 'n', 'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n', 'प': 'p',
    'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm', 'य': 'y', 'र': 'r', 'ल': 'l',
    'व': 'v', 'श': 'sh', 'ष': 'sh', 'स': 's', 'ह': 'h', 'ळ': 'l', 'ऱ': 'r',
}
VOWEL_SIGNS = {
    'ा': 'aa', 'ि': 'i', 'ी': 'ee', 'ु': 'u', 'ू': 'oo', 'ृ': 'ri',
    'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au', 'ॅ': 'a', 'ॉ': 'o',
}


def transliterate_devanagari(value):
    """Return a readable Latin fallback for an unrecognized official value."""
    value = str(value or '').translate(DEVANAGARI_DIGITS)
    output = []
    index = 0
    while index < len(value):
        character = value[index]
        if character in CONSONANTS:
            output.append(CONSONANTS[character])
            next_character = value[index + 1] if index + 1 < len(value) else ''
            if next_character in VOWEL_SIGNS:
                output.append(VOWEL_SIGNS[next_character])
                index += 1
            elif next_character == '्':
                index += 1
            else:
                output.append('a')
        elif character in INDEPENDENT_VOWELS:
            output.append(INDEPENDENT_VOWELS[character])
        elif character in {'ं', 'ँ'}:
            output.append('n')
        elif character == 'ः':
            output.append('h')
        elif character not in {'़', '्'}:
            output.append(character)
        index += 1

    text = re.sub(r'\s+', ' ', ''.join(output)).strip()
    return text[:1].upper() + text[1:] if text else text


def canonical_market_crop(value):
    """Return a stable English crop key for mixed MSAMB/Agmarknet history."""
    value = str(value or '').strip()
    return CROP_NAMES_EN.get(value, value)


def market_crop_aliases(value):
    """Return all stored English and Marathi names for one crop key."""
    canonical = canonical_market_crop(value)
    aliases = {canonical, str(value or '').strip()}
    aliases.update(
        marathi for marathi, english in CROP_NAMES_EN.items()
        if english == canonical
    )
    return sorted(alias for alias in aliases if alias)


def localize_market_crop_name(value, language):
    canonical = canonical_market_crop(value)
    if language == 'en':
        return canonical if not re.search(r'[\u0900-\u097f]', canonical) else transliterate_devanagari(canonical)
    if language == 'hi':
        return CROP_NAMES_HI_BY_EN.get(canonical, canonical)
    marathi_by_english = {english: marathi for marathi, english in CROP_NAMES_EN.items()}
    return marathi_by_english.get(canonical, canonical)


def canonical_market_committee(value):
    value = str(value or '').strip()
    value = re.sub(r'^APMC\s*[-:]?\s*', '', value, flags=re.IGNORECASE)
    return MARKET_NAMES_EN.get(value, value)


def localize_market_committee_name(value, language):
    canonical = canonical_market_committee(value)
    if language == 'en':
        return canonical if not re.search(r'[\u0900-\u097f]', canonical) else transliterate_devanagari(canonical)
    marathi_by_english = {english: marathi for marathi, english in MARKET_NAMES_EN.items()}
    return marathi_by_english.get(canonical, canonical)


def localize_market_unit(value, language):
    value = str(value or '').strip()
    english = UNIT_NAMES['en'].get(value, value)
    if language == 'en':
        return english
    return {'Quintal': 'क्विंटल', 'Number': 'नग'}.get(english, value)


def localize_market_payload(payload, language):
    """Localize report record values without changing the shared source cache."""
    if language == 'mr':
        payload['language'] = 'mr'
        return payload

    if language == 'en':
        for record in payload.get('prices', []):
            record['crop'] = CROP_NAMES_EN.get(record['crop'], transliterate_devanagari(record['crop']))
            record['market'] = MARKET_NAMES_EN.get(record['market'], transliterate_devanagari(record['market']))
            record['variety'] = VARIETY_NAMES_EN.get(record['variety'], transliterate_devanagari(record['variety']))
            record['unit'] = UNIT_NAMES['en'].get(record['unit'], transliterate_devanagari(record['unit']))
        payload['language'] = 'en'
        return payload

    # Market names and many commodity names are shared across Marathi and Hindi.
    # Translate values whose Hindi form differs; keep official proper nouns intact.
    hindi_crops = {
        'भेडी': 'भिंडी', 'वांगी': 'बैंगन', 'बटाटा': 'आलू', 'कांदा': 'प्याज',
        'कोथिंबिर': 'धनिया पत्ती', 'मिरची (हिरवी)': 'हरी मिर्च',
        'मिरची (लाल)': 'लाल मिर्च', 'हरभरा': 'चना', 'वाटाणा': 'मटर',
        'शेवगा': 'सहजन', 'आवळा': 'आंवला', 'डाळींब': 'अनार', 'पेरु': 'अमरूद',
        'सिताफळ': 'शरीफा', 'कारली': 'करेला', 'दुधी भोपळा': 'लौकी',
        'भोपळा': 'कद्दू', 'रताळी': 'शकरकंद', 'तोंडली': 'कुंदरू',
    }
    hindi_varieties = {
        'लोकल': 'स्थानीय', 'हायब्रीड': 'संकर', 'हिरवा': 'हरा', 'हिरवी': 'हरी',
        'पांढरा': 'सफेद', 'पांढरी': 'सफेद', 'पिवळा': 'पीला', 'पिवळी': 'पीली',
        'काळा': 'काला', 'लाल': 'लाल', '---': 'उल्लेखित नहीं', '----': 'उल्लेखित नहीं',
    }
    for record in payload.get('prices', []):
        original_crop = record['crop']
        english_crop = CROP_NAMES_EN.get(original_crop)
        record['crop'] = CROP_NAMES_HI_BY_EN.get(
            english_crop, hindi_crops.get(original_crop, original_crop)
        )

        original_variety = record['variety']
        english_variety = VARIETY_NAMES_EN.get(original_variety)
        record['variety'] = VARIETY_NAMES_HI_BY_EN.get(
            english_variety, hindi_varieties.get(original_variety, original_variety)
        )
        record['unit'] = UNIT_NAMES['hi'].get(record['unit'], record['unit'])
    payload['language'] = 'hi'
    return payload
