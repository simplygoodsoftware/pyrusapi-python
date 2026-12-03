import unittest
from unittest.mock import patch

from pyrus.client import PyrusAPI


class GetProfileTests(unittest.TestCase):
    def test_sends_include_inactive_to_profile(self):
        client = PyrusAPI(access_token='test-token')
        for options, expected in (({}, False), ({'include_inactive': False}, False),
                                  ({'include_inactive': True}, True)):
            with self.subTest(options=options), patch.object(client, '_perform_get_request', return_value={}) as get:
                client.get_profile(**options)
                get.assert_called_once_with('/profile?include_inactive={}'.format(expected))
