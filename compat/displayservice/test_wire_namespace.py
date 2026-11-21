# SPDX-License-Identifier: Apache-2.0
import unittest

from wire_namespace import adapt


class CppNamespaceTest(unittest.TestCase):
    def test_cpp_namespace_and_includes(self):
        source = '''#include <lineage/frameworks/displayservice/1.0/IDisplayService.h>
#ifndef HIDL_GENERATED_LINEAGE_FRAMEWORKS_DISPLAYSERVICE_V1_0_IDISPLAYSERVICE_H
namespace lineage {
::lineage::frameworks::displayservice::V1_0::IDisplayService* service;
}
'''
        result = adapt(source)
        self.assertIn('#include <android/frameworks/displayservice/1.0/IDisplayService.h>', result)
        self.assertIn('namespace android {', result)
        self.assertIn('::android::frameworks::displayservice::V1_0::IDisplayService', result)
        self.assertNotIn('LINEAGE_FRAMEWORKS_DISPLAYSERVICE_', result)

    def test_wire_descriptor_and_hash_chain_unchanged(self):
        source = '''namespace lineage {
const char* IDisplayService::descriptor("lineage.frameworks.displayservice@1.0::IDisplayService");
uint8_t hash[4] = {0x12, 0x34, 0xab, 0xcd};
}
'''
        result = adapt(source)
        self.assertIn('"lineage.frameworks.displayservice@1.0::IDisplayService"', result)
        self.assertIn('uint8_t hash[4] = {0x12, 0x34, 0xab, 0xcd};', result)
        self.assertEqual(adapt(result), result)


if __name__ == '__main__':
    unittest.main()
