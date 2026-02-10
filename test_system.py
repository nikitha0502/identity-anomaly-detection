#!/usr/bin/env python3
"""
System Test Script - Verify all components are working
Run this to check if the system is ready to demo
"""

import sys
import importlib

def test_imports():
    """Test if all required packages are installed"""
    print("=" * 60)
    print("Testing Python Package Imports")
    print("=" * 60)
    
    required_packages = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'pandas': 'Pandas',
        'numpy': 'NumPy',
        'sklearn': 'Scikit-learn',
        'matplotlib': 'Matplotlib',
        'seaborn': 'Seaborn',
        'plotly': 'Plotly'
    }
    
    all_ok = True
    for package, name in required_packages.items():
        try:
            importlib.import_module(package)
            print(f"✅ {name:20s} - OK")
        except ImportError as e:
            print(f"❌ {name:20s} - MISSING")
            print(f"   Install with: pip install {package.replace('_', '-')}")
            all_ok = False
    
    return all_ok

def test_core_modules():
    """Test if core project modules can be imported"""
    print("\n" + "=" * 60)
    print("Testing Core Project Modules")
    print("=" * 60)
    
    modules = {
        'src.intelligence_layer': 'Intelligence Layer',
        'src.user_baseline_engine': 'User Baseline Engine',
    }
    
    all_ok = True
    for module, name in modules.items():
        try:
            importlib.import_module(module)
            print(f"✅ {name:30s} - OK")
        except Exception as e:
            print(f"❌ {name:30s} - ERROR")
            print(f"   {str(e)}")
            all_ok = False
    
    return all_ok

def test_file_structure():
    """Test if required files exist"""
    print("\n" + "=" * 60)
    print("Testing File Structure")
    print("=" * 60)
    
    import os
    
    required_files = {
        'enhanced_intelligence_demo.py': 'Main Demo Script',
        'ml_model_web_demo.py': 'ML Model Selector',
        'src/intelligence_layer.py': 'Intelligence Layer',
        'src/user_baseline_engine.py': 'User Baseline Engine',
        'src/simple_api_server.py': 'API Server',
        'templates/intelligence_demo.html': 'Intelligence Demo Template',
        'templates/ml_demo.html': 'ML Demo Template',
        'requirements.txt': 'Requirements File',
        'README.md': 'README Documentation'
    }
    
    all_ok = True
    for file_path, name in required_files.items():
        if os.path.exists(file_path):
            print(f"✅ {name:30s} - EXISTS")
        else:
            print(f"❌ {name:30s} - MISSING")
            all_ok = False
    
    # Check if data directory exists, create if not
    if not os.path.exists('data'):
        os.makedirs('data')
        print(f"📁 Created 'data' directory")
    else:
        print(f"✅ {'Data Directory':30s} - EXISTS")
    
    return all_ok

def test_intelligence_layer():
    """Test the intelligence layer functionality"""
    print("\n" + "=" * 60)
    print("Testing Intelligence Layer Functionality")
    print("=" * 60)
    
    try:
        from src.intelligence_layer import IntelligenceLayer
        
        # Initialize intelligence layer
        intelligence = IntelligenceLayer()
        print("✅ Intelligence Layer initialized")
        
        # Test with a sample activity
        test_activity = {
            'timestamp': '2026-01-25 10:00:00',
            'user_id': 'test.user',
            'action': 'login',
            'location': 'New York',
            'device': 'laptop',
            'resource': 'email',
            'success': True,
            'session_duration': 120,
            'ip_address': '192.168.1.100',
            'user_agent': 'Mozilla/5.0'
        }
        
        test_profile = {
            'primary_location': 'New York',
            'primary_device': 'laptop',
            'avg_login_hour': 10,
            'role': 'user',
            'typical_resources': ['email', 'file_server']
        }
        
        # Run analysis
        report = intelligence.analyze_activity(test_activity, 0.3, test_profile)
        
        if 'risk_score' in report and 'attack_type' in report:
            print("✅ Intelligence analysis working")
            print(f"   Risk Score: {report['risk_score']}/100")
            print(f"   Attack Type: {report['attack_type']}")
            return True
        else:
            print("❌ Intelligence analysis incomplete")
            return False
            
    except Exception as e:
        print(f"❌ Intelligence Layer test failed: {str(e)}")
        return False

def test_user_baseline_engine():
    """Test the user baseline engine"""
    print("\n" + "=" * 60)
    print("Testing User Baseline Engine")
    print("=" * 60)
    
    try:
        from src.user_baseline_engine import UserBaselineEngine
        
        # Initialize engine
        engine = UserBaselineEngine()
        print("✅ User Baseline Engine initialized")
        
        # Create a test baseline
        test_activities = [
            {
                'timestamp': '2026-01-20 09:00:00',
                'location': 'New York',
                'device': 'laptop',
                'resource': 'email',
                'success': True,
                'session_duration': 120
            }
        ] * 10
        
        baseline = engine.create_user_baseline('test.user', 'user', test_activities)
        
        if 'user_id' in baseline and 'role' in baseline:
            print("✅ User baseline creation working")
            print(f"   User: {baseline['user_id']}")
            print(f"   Role: {baseline['role']}")
            print(f"   Confidence: {baseline['confidence_score']:.2f}")
            return True
        else:
            print("❌ User baseline creation incomplete")
            return False
            
    except Exception as e:
        print(f"❌ User Baseline Engine test failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "IDENTITY ANOMALY DETECTION SYSTEM" + " " * 15 + "║")
    print("║" + " " * 18 + "System Test Suite" + " " * 23 + "║")
    print("╚" + "=" * 58 + "╝")
    print("\n")
    
    results = []
    
    # Run tests
    results.append(("Package Imports", test_imports()))
    results.append(("Core Modules", test_core_modules()))
    results.append(("File Structure", test_file_structure()))
    results.append(("Intelligence Layer", test_intelligence_layer()))
    results.append(("User Baseline Engine", test_user_baseline_engine()))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:30s} {status}")
    
    print("=" * 60)
    print(f"Results: {passed}/{total} tests passed")
    print("=" * 60)
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready to run.")
        print("\n📋 Quick Start Commands:")
        print("   python enhanced_intelligence_demo.py  # Main demo")
        print("   python ml_model_web_demo.py           # ML selector")
        print("   python src/simple_api_server.py       # API server")
        print("\n📖 See QUICK_START.md for detailed instructions")
        return 0
    else:
        print("\n⚠️  SOME TESTS FAILED! Please fix the issues above.")
        print("\n💡 Common fixes:")
        print("   pip install -r requirements.txt")
        print("   pip install flask-cors")
        print("\n📖 See PROJECT_STATUS_AND_FIXES.md for troubleshooting")
        return 1

if __name__ == "__main__":
    sys.exit(main())
