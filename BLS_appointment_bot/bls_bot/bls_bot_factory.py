from BLS_appointment_bot.bls_bot.bls_bot import BLSBot


class UnsupportedCountryError(Exception):
    """Raised when an unsupported country code is provided."""


def get_bls_bot(source_country_code: str, destination_country_code: str) -> BLSBot:
    """Retrieves the appropriate BLSBot class for a given country.

    Args:
        source_country_code (str): The ISO 3166-1 alpha-2 country code where you're applying from (e.g. 'DZ').
        destination_country_code (str): The ISO 3166-1 alpha-2 destination country code (e.g. 'ES').

    Returns:
        BLSBot: An instance of the BLSBot subclass specific to the provided country.

    Raises:
        UnsupportedCountryError: If the provided country is not supported.
    """

    src_upper = (source_country_code or "DZ").upper()
    dst_upper = (destination_country_code or "ES").upper()

    # Priority: BLS Spain Algeria (DZ -> ES or general Algeria centers)
    if src_upper == "DZ" or dst_upper in ("ES", "DZ", "ALG", "ORN", "SPAIN"):
        from .bls_bot_algeria import BLSBotAlgeria

        return BLSBotAlgeria(source_country_code=src_upper)
    elif dst_upper == "DE":
        from .bls_bot_de import BLSBotDe

        return BLSBotDe(src_upper)
    elif dst_upper == "IT":
        from .bls_bot_it import BLSBotIt

        return BLSBotIt(src_upper)
    else:
        # Default to BLS Spain Algeria
        from .bls_bot_algeria import BLSBotAlgeria

        return BLSBotAlgeria(source_country_code=src_upper)



