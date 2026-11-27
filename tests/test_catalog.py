from privacy_policy_generator.catalog import (
    DATA_TYPES,
    PAYMENT_SERVICES,
    PRODUCT_TYPES,
    RIGHTS_REGIONS,
    SERVICES,
)


def test_data_types_have_all_fields():
    for key, item in DATA_TYPES.items():
        assert key
        for field in ("label", "collect", "use", "retention"):
            assert item[field].strip(), f"{key} is missing {field}"


def test_services_have_all_fields():
    for key, item in SERVICES.items():
        assert key
        for field in ("label", "purpose", "note"):
            assert item[field].strip(), f"{key} is missing {field}"


def test_products_and_rights_have_labels():
    for key, label in PRODUCT_TYPES.items():
        assert key and label.strip()
    for key, label in RIGHTS_REGIONS.items():
        assert key and label.strip()


def test_payment_services_exist_in_catalog():
    assert PAYMENT_SERVICES
    assert PAYMENT_SERVICES <= set(SERVICES)
