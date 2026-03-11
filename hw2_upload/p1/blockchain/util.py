import random
import binascii
from ecdsa import SigningKey, VerifyingKey
import hashlib

def sha256_2_string(string_to_hash: str) -> str:
    """ Returns the SHA256^2 hash of a given string input
    in hexadecimal format.

    Args:
        string_to_hash (str): Input string to hash twice

    Returns:
        str: Output of double-SHA256 encoded as hexadecimal string.
    """

    # (hint): feed binary data directly between the two SHA256 rounds

    # Placeholder for (1a)
    return hashlib.sha256(hashlib.sha256(string_to_hash.encode("utf-8")).digest()).hexdigest()

def encode_as_str(list_to_encode, sep = "|"):
    """ Encodes a list as a string with given separator.

    Args:
        list_to_encode (:obj:`list` of :obj:`Object`): List of objects to convert to strings.
        sep (str, optional): Separator to join objects with.
    """
    return sep.join([str(x) for x in list_to_encode])

def nonempty_intersection(list1, list2):
    """ Returns true iff two lists have a nonempty intersection. """
    return len(list(set(list1) & set(list2))) > 0

def remove_empties(list):
    return [x for x in list if x != ""]

def run_async(func):
    """
    Function decorator that runs *func* in a background thread and returns the
    :class:`threading.Thread` object.

    Example::
        @run_async
        def task():
            ...

        t = task()
        t.join()
    """
    from threading import Thread
    from functools import wraps

    @wraps(func)
    def async_func(*args, **kwargs):
        func_hl = Thread(target = func, args = args, kwargs = kwargs)
        func_hl.start()
        return func_hl

    return async_func

def sign_message(message: str, secret_key: str) -> str:
    """ Sign a message using a 64-bit hex string secret key. """
    sk = SigningKey.from_string(binascii.unhexlify(secret_key))
    signature = sk.sign(message.encode("utf-8"))
    return signature.hex()

def is_message_signed(message, hex_sig, public_key):
    # Decode signature to bytes, verify it
    try:
        signature = binascii.unhexlify(hex_sig)
        pk = VerifyingKey.from_string(binascii.unhexlify(public_key))
    except binascii.Error:
        return False
    try:
        return pk.verify(signature, message.encode("utf-8"))
    except ecdsa.keys.BadSignatureError:
        return False
