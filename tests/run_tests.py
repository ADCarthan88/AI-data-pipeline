# File: run_tests.py
# Location: /tests/

import unittest
import sys
import os
import importlib.util

def run_all_tests():
    """Run all pipeline tests and report results"""
    
    print("🚀 Starting AI Data Pipeline Test Suite")
    print("=" * 50)
    
    # Test modules to run
    test_modules = [
        'test_pipeline',
        'test_dag_validation', 
        'integration_test'
    ]
    
    total_tests = 0
    passed_tests = 0
    failed_tests = 0
    
    for module_name in test_modules:
        print(f"\n📋 Running {module_name}...")
        
        try:
            # Import test module
            spec = importlib.util.spec_from_file_location(
                module_name, 
                os.path.join(os.path.dirname(__file__), f"{module_name}.py")
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Run tests
            loader = unittest.TestLoader()
            suite = loader.loadTestsFromModule(module)
            runner = unittest.TextTestRunner(verbosity=2)
            result = runner.run(suite)
            
            # Track results
            total_tests += result.testsRun
            passed_tests += result.testsRun - len(result.failures) - len(result.errors)
            failed_tests += len(result.failures) + len(result.errors)
            
            if result.wasSuccessful():
                print(f"✅ {module_name}: ALL TESTS PASSED")
            else:
                print(f"❌ {module_name}: {len(result.failures + result.errors)} TESTS FAILED")
                
        except Exception as e:
            print(f"❌ {module_name}: IMPORT ERROR - {str(e)}")
            failed_tests += 1
    
    # Final report
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY")
    print("=" * 50)
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {failed_tests}")
    
    if failed_tests == 0:
        print("🎉 ALL TESTS PASSED - Pipeline is 100% functional!")
        return True
    else:
        print(f"⚠️  {failed_tests} tests failed - Pipeline needs fixes")
        return False

if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)