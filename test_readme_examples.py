#!/usr/bin/env python3
"""
Test script to verify README examples work.
"""

import hats

def test_readme_basic_usage():
    """Test the basic usage examples from README."""
    print("=== Testing README Basic Usage Examples ===")
    
    # Test 1: simple nmap call (using --help instead of actual scan)
    print("1. Testing nmap function...")
    try:
        r = hats.nmap("--help")
        print(f"✅ nmap function works")
        print(f"   Return type: {type(r)}")
        if isinstance(r, dict):
            print(f"   Keys available: {list(r.keys())}")
    except Exception as e:
        print(f"❌ nmap function failed: {e}")
    
    # Test 2: gobuster function (using --help)
    print("\n2. Testing gobuster function...")
    try:
        g = hats.gobuster("--help")
        print(f"✅ gobuster function works")
        print(f"   Return type: {type(g)}")
        if isinstance(g, dict):
            print(f"   Keys available: {list(g.keys())}")
    except Exception as e:
        print(f"❌ gobuster function failed: {e}")
    
    # Test 3: john function (using --help)
    print("\n3. Testing john function...")
    try:
        j = hats.john("--help")
        print(f"✅ john function works")
        print(f"   Return type: {type(j)}")
        if isinstance(j, dict):
            print(f"   Keys available: {list(j.keys())}")
    except Exception as e:
        print(f"❌ john function failed: {e}")

def test_comprehensive_api():
    """Test the comprehensive API from README."""
    print("\n=== Testing Comprehensive API ===")
    
    try:
        from hats import HATS
        engine = HATS()
        print("✅ HATS class import works")
        
        # Test if engine has expected methods
        methods = ['nmap', 'gobuster', 'john', 'report']
        for method in methods:
            if hasattr(engine, method):
                print(f"✅ HATS.{method} method exists")
            else:
                print(f"❌ HATS.{method} method missing")
                
    except Exception as e:
        print(f"❌ HATS comprehensive API failed: {e}")

def test_available_tools():
    """Test what tools are actually available."""
    print("\n=== Available Tools Test ===")
    
    # Expected tools by category
    expected_tools_by_category = {
        'Reconnaissance': ['nmap', 'masscan', 'rustscan'],
        'Web Enumeration': ['gobuster', 'dirb', 'nikto', 'nuclei', 'dirsearch'],
        'Exploitation': ['sqlmap', 'hydra', 'medusa', 'ncrack', 'msfvenom'],
        'Password Cracking': ['john', 'hashcat', 'aircrack_ng', 'hashid', 'hash_identifier'],
        'Active Directory': ['enum4linux', 'smbmap', 'smbclient', 'rpcclient', 'showmount'],
        'Vulnerability Search': ['searchsploit'],
        'Forensics': ['binwalk', 'foremost', 'strings', 'file', 'hexdump'],
        'Network Analysis': ['wireshark_cli', 'tcpdump'],
        'System Analysis': ['netstat', 'ss', 'lsof', 'ps'],
        'Documentation': ['report']
    }
    
    # Comprehensive list of Kali Linux CLI tools now in HATS
    tools_to_check = [
        'nmap', 'masscan', 'rustscan', 'gobuster', 'dirb', 'nikto', 'nuclei', 'dirsearch',
        'sqlmap', 'hydra', 'medusa', 'ncrack', 'msfvenom', 'john', 'hashcat', 'aircrack_ng',
        'hashid', 'hash_identifier', 'enum4linux', 'smbmap', 'smbclient', 'rpcclient', 'showmount',
        'searchsploit', 'binwalk', 'foremost', 'strings', 'file', 'hexdump', 'wireshark_cli',
        'tcpdump', 'netstat', 'ss', 'lsof', 'ps', 'report'
    ]
    
    total_tools = 0
    available_tools = 0
    
    for category, tools in expected_tools_by_category.items():
        print(f"\n{category}:")
        for tool in tools:
            total_tools += 1
            if hasattr(hats, tool):
                print(f"  ✅ {tool}")
                available_tools += 1
            else:
                print(f"  ❌ {tool}")
    
    print(f"\n📊 Summary: {available_tools}/{total_tools} tools available ({available_tools/total_tools*100:.1f}%)")

def test_tool_categories():
    """Test tools from different categories to ensure variety works."""
    print("\n=== Category Testing ===")
    
    test_cases = [
        ('Network Scanner', 'nmap', '--help'),
        ('Web Scanner', 'gobuster', 'version'),
        ('Password Tool', 'john', '--help'),
        ('Wireless Tool', 'aircrack', '--help'),
        ('Forensics Tool', 'binwalk', '--help'),
        ('DNS Tool', 'dnsrecon', '--help'),
    ]
    
    for category, tool, test_arg in test_cases:
        if hasattr(hats, tool):
            try:
                print(f"Testing {category} ({tool})... ", end="")
                tool_func = getattr(hats, tool)
                result = tool_func(test_arg)
                print("✅ Works")
            except Exception as e:
                print(f"❌ Error: {e}")
        else:
            print(f"❌ {category} ({tool}) not available")

if __name__ == "__main__":
    test_readme_basic_usage()
    test_comprehensive_api()
    test_available_tools()
    test_tool_categories()
    print("\n=== Test Complete ===")
