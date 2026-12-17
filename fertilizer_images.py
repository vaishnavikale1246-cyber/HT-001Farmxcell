"""Map fertilizer catalog records to locally stored product photographs."""

import re


FERTILIZER_IMAGE_FILES = {
    'urea': 'urea-iffco.jpeg',
    'dap': 'dap-iffco.png',
    'npk': 'npk-iffco.png',
    'mop': 'mop-ipl.png',
    'ssp': 'ssp-ipl.png',
    'zinc': 'zinc-iffco.png',
    'micronutrient': 'micronutrient-boron-iffco.jpg',
    'biofertilizer': 'biofertilizer-rhizobium-iffco.jpg',
    'organic': 'organic-sagarika-iffco.png',
    'nano-urea': 'nano-urea-iffco.png',
    'nano-dap': 'nano-dap-iffco.png',
}


def fertilizer_image_key(name, fertilizer_type=''):
    """Return a photo only when it matches the named product.

    A generic fertilizer type is deliberately not enough: showing the same bag
    for unrelated products is more misleading than showing the neutral fallback.
    """
    text = re.sub(r'\s+', ' ', f'{name or ""} {fertilizer_type or ""}').strip().lower()
    product_name = re.sub(r'\s+', ' ', str(name or '')).strip().lower()

    if 'nano' in text and ('dap' in text or 'di-ammonium' in text or 'diammonium' in text):
        return 'nano-dap'
    if 'nano' in text and 'urea' in text:
        return 'nano-urea'

    if 'rhizobium' in product_name:
        return 'biofertilizer'

    if 'sagarika' in product_name or 'seaweed granule' in product_name:
        return 'organic'

    if re.fullmatch(r'(neem coated )?urea(?: \(.*\))?', product_name):
        return 'urea'
    if re.fullmatch(r'(dap|di-ammonium phosphate|diammonium phosphate)(?: \(.*\))?', product_name):
        return 'dap'
    if re.fullmatch(r'(mop|muriate of potash)(?: \(.*\))?', product_name):
        return 'mop'
    if re.fullmatch(r'(ssp|single super phosphate)(?: \(.*\))?', product_name):
        return 'ssp'
    if '10-26-26' in product_name or '10:26:26' in product_name:
        return 'npk'
    if ('zinc sulphate' in product_name or 'zinc sulfate' in product_name) and (
        'mono' in product_name or '33' in product_name
    ):
        return 'zinc'

    if 'boron 14.5' in product_name or 'boron 14.5%' in product_name:
        return 'micronutrient'

    return None
