"""Apply administrator-reviewed translations to API records."""

import crop_translation_seed as crop_fallback
import fertilizer_translation_seed as fertilizer_fallback
import loan_translation_seed as loan_fallback


SUPPORTED_LANGUAGES = {'en', 'hi', 'mr'}

TRANSLATABLE_FIELDS = {
    'crop': {
        'name', 'category', 'season', 'duration', 'soil', 'ph_range',
        'temperature', 'rainfall', 'yield_per_acre', 'market_price',
        'estimated_profit',
    },
    'fertilizer': {'name', 'type', 'nutrients', 'dosage', 'description'},
    'loan': {
        'name', 'short_name', 'type', 'region', 'description', 'interest',
        'max_amount', 'benefits',
    },
    'calendar_profile': {'region'},
    'calendar_activity': {
        'activity_type', 'growth_stage', 'title', 'guidance', 'priority'
    },
    'calendar_risk': {
        'disease_name', 'risk_level', 'trigger_conditions', 'symptoms',
        'precautions', 'monitoring_frequency',
    },
}


def normalize_language(value):
    language = str(value or '').strip().lower()
    return language if language in SUPPORTED_LANGUAGES else 'en'


def fetch_translation_map(cursor, entity_type, entity_ids, language):
    language = normalize_language(language)
    identifiers = [int(value) for value in entity_ids if value is not None]
    if language == 'en' or not identifiers:
        return {}

    cursor.execute(
        """
        SELECT entity_id, field_name, translated_text
        FROM content_translations
        WHERE entity_type=%s AND language_code=%s AND reviewed=TRUE
              AND entity_id = ANY(%s)
        """,
        (entity_type, language, identifiers),
    )
    return {
        (row[0], row[1]): row[2]
        for row in cursor.fetchall()
    }


def _fallback_translation(entity_type, original, database_field, response_field, language):
    """Return a reviewed catalog translation when a DB overlay is absent.

    Administrator-provided translation rows remain authoritative. Unknown or newly
    created records keep their original text until an administrator translates them.
    """
    if language == 'en':
        return None

    value = original.get(response_field)
    if value in (None, ''):
        return None

    try:
        if entity_type == 'crop':
            direct_maps = {
                'name': crop_fallback.NAME_TRANSLATIONS,
                'category': crop_fallback.CATEGORY_TRANSLATIONS,
                'season': crop_fallback.SEASON_TRANSLATIONS,
                'soil': crop_fallback.SOIL_TRANSLATIONS,
            }
            if database_field in direct_maps and value in direct_maps[database_field]:
                return crop_fallback._pick(direct_maps[database_field], value, language)
            translators = {
                'duration': crop_fallback.translate_duration,
                'yield_per_acre': crop_fallback.translate_yield,
                'market_price': crop_fallback.translate_market_price,
                'estimated_profit': crop_fallback.translate_profit,
            }
            if database_field in translators:
                return translators[database_field](value, language)

        if entity_type == 'fertilizer':
            if database_field == 'name':
                return fertilizer_fallback.translate_name(value, language)
            if database_field == 'type' and value in fertilizer_fallback.TYPE_TRANSLATIONS:
                return fertilizer_fallback._pick(
                    fertilizer_fallback.TYPE_TRANSLATIONS, value, language
                )
            if database_field == 'nutrients':
                return fertilizer_fallback.translate_nutrients(value, language)
            if database_field == 'dosage' and value in fertilizer_fallback.DOSAGE_TRANSLATIONS:
                return fertilizer_fallback._pick(
                    fertilizer_fallback.DOSAGE_TRANSLATIONS, value, language
                )
            if database_field == 'description':
                return fertilizer_fallback.translate_description(
                    int(original['id']),
                    original['name'],
                    original['nutrients'],
                    language,
                )

        if entity_type == 'loan':
            direct_maps = {
                'name': loan_fallback.NAME_TRANSLATIONS,
                'type': loan_fallback.TYPE_TRANSLATIONS,
                'description': loan_fallback.DESCRIPTION_TRANSLATIONS,
                'interest': loan_fallback.INTEREST_TRANSLATIONS,
                'max_amount': loan_fallback.AMOUNT_TRANSLATIONS,
                'benefits': loan_fallback.BENEFIT_TRANSLATIONS,
            }
            if database_field in direct_maps and value in direct_maps[database_field]:
                return loan_fallback._pick(direct_maps[database_field], value, language)
            if database_field == 'region' and str(value).strip().lower() == 'india':
                return 'भारत'
    except (AttributeError, KeyError, TypeError, ValueError):
        # The fallback catalog deliberately does not guess translations for new data.
        return None
    return None


def apply_record_translations(cursor, entity_type, records, language, field_map):
    """Overlay translated database fields while retaining English fallbacks."""
    language = normalize_language(language)
    translations = fetch_translation_map(
        cursor,
        entity_type,
        [record.get('id') for record in records],
        language,
    )
    for record in records:
        original = dict(record)
        for database_field, response_field in field_map.items():
            translated = translations.get((record.get('id'), database_field))
            if not translated:
                translated = _fallback_translation(
                    entity_type,
                    original,
                    database_field,
                    response_field,
                    language,
                )
            if translated:
                record[response_field] = translated
    return records
