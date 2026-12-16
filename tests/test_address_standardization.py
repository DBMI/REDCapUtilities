"""
Module test_address_standardization.py, which performs automated
testing of the AddressStandardizer class.
"""

import pandas
from pandas.testing import assert_series_equal

from src.redcaputilities.address_standardizer import AddressStandardizer


def test_address_standardization():
    addr_stndzer = AddressStandardizer()
    assert isinstance(addr_stndzer, AddressStandardizer)

    address_raw = "123 2nd Avenue #234"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "123 2ND AVE APT 234"

    address_raw = "123 2nd Avenue Apt 234"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "123 2ND AVE APT 234"

    address_raw = "123 West Maple Street"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "123 W MAPLE ST"

    address_raw = "123 W. Maple Street"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "123 W MAPLE ST"

    address_raw = "123 Apple Boulevard"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "123 APPLE BLVD"

    address_raw = "123Apple Boulevard"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "123 APPLE BLVD"

    address_raw = "12N Lakeside Drive"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "12N LAKESIDE DR"

    address_raw = "P.O. Box 1234"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "PO BOX 1234"

    address_raw = "P O Box 1234"
    address_standardized = addr_stndzer.standardize_street_address(address_raw)
    assert isinstance(address_standardized, str)
    assert address_standardized == "PO BOX 1234"


def test_address_standardization_list(address_list, address_list_proper):
    addr_stndzer = AddressStandardizer()
    assert isinstance(addr_stndzer, AddressStandardizer)

    addresses_cleaned = addr_stndzer.standardize_street_address(address=address_list)
    assert isinstance(addresses_cleaned, list)
    assert addresses_cleaned == address_list_proper


def test_address_standardization_series(address_series, address_series_proper):
    addr_stndzer = AddressStandardizer()

    addresses_cleaned = addr_stndzer.standardize_street_address(address_series)
    assert isinstance(addresses_cleaned, pandas.Series)

    assert_series_equal(addresses_cleaned, address_series_proper)


if __name__ == "__main__":
    pass
