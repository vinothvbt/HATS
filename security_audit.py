#!/usr/bin/env python3
"""
Security Audit and Validation Script for HATS Tools Configuration
Validates the tools.yaml against security best practices
"""

import yaml
import re
from collections import defaultdict

def load_tools_config():
    """Load and parse the tools.yaml configuration."""
    with open('/home/kali/Desktop/HATS/configs/tools.yaml', 'r') as f:
        return yaml.safe_load(f)

def check_security_issues(config):
    """Check for various security issues in the configuration."""
    issues = []
    warnings = []
    
    tools = config.get('tools', {})
    
    # Check for duplicates
    commands = defaultdict(list)
    for tool_name, tool_config in tools.items():
        cmd = tool_config.get('command', '')
        commands[cmd].append(tool_name)
    
    for cmd, tool_names in commands.items():
        if len(tool_names) > 1:
            issues.append(f"DUPLICATE COMMAND: {cmd} used by tools: {', '.join(tool_names)}")
    
    # Check for security anti-patterns
    for tool_name, tool_config in tools.items():
        defaults = tool_config.get('defaults', {})
        flags = defaults.get('flags', '')
        
        # Check for problematic defaults
        if 'admin' in str(defaults.values()).lower():
            warnings.append(f"{tool_name}: Uses predictable 'admin' username")
        
        if '127.0.0.1' in str(defaults.values()):
            issues.append(f"{tool_name}: Uses localhost IP (127.0.0.1) - major OPSEC failure")
        
        if '4444' in str(defaults.values()):
            issues.append(f"{tool_name}: Uses common backdoor port 4444 - easily detected")
        
        if '--force' in flags:
            warnings.append(f"{tool_name}: Uses --force flag which bypasses safety checks")
        
        if re.search(r'-t\s*[5-9]\d+|-t\s*\d{3,}', flags):
            warnings.append(f"{tool_name}: Uses high thread count - may trigger IDS")
        
        if 'rate=1000' in flags or 'rate=10' in str(defaults.values()):
            warnings.append(f"{tool_name}: High scan rate may trigger network defenses")
        
        if re.search(r'ulimit.*[5-9]\d{3,}', flags):
            warnings.append(f"{tool_name}: High ulimit may exhaust system resources")
        
        # Check for positive security features
        if 'random' in flags.lower():
            print(f"✅ {tool_name}: Good - Uses randomization for stealth")
        
        if 'delay' in flags.lower() or 'pause' in flags.lower():
            print(f"✅ {tool_name}: Good - Uses delays to avoid detection")
        
        if 'useragent' in flags.lower() or 'user-agent' in flags.lower():
            print(f"✅ {tool_name}: Good - Uses custom user agent")

    return issues, warnings

def check_opsec_compliance(config):
    """Check for OPSEC (Operational Security) compliance."""
    opsec_issues = []
    
    tools = config.get('tools', {})
    
    # Network scanners should use stealth options
    stealth_tools = ['nmap', 'masscan', 'rustscan', 'zmap']
    for tool in stealth_tools:
        if tool in tools:
            flags = tools[tool].get('defaults', {}).get('flags', '')
            if '-T4' in flags or '-T5' in flags:
                opsec_issues.append(f"{tool}: Uses aggressive timing (-T4/-T5) - easily detected")
            if not any(x in flags.lower() for x in ['random', 'batch-size', 'source-port']):
                opsec_issues.append(f"{tool}: Missing randomization options")
    
    # Web scanners should use delays and user-agent rotation
    web_tools = ['gobuster', 'dirb', 'nikto', 'wfuzz', 'ffuf']
    for tool in web_tools:
        if tool in tools:
            flags = tools[tool].get('defaults', {}).get('flags', '')
            if not any(x in flags.lower() for x in ['delay', 'pause', '-z', '-s', '-p ', 'rate']):
                opsec_issues.append(f"{tool}: Missing request delays - may trigger rate limiting")
    
    return opsec_issues

def validate_paths_and_dependencies(config):
    """Validate file paths and dependencies."""
    path_issues = []
    
    tools = config.get('tools', {})
    
    for tool_name, tool_config in tools.items():
        defaults = tool_config.get('defaults', {})
        
        # Check for hardcoded paths
        for key, value in defaults.items():
            if isinstance(value, str) and '/usr/share' in value:
                # This is actually OK for Kali Linux
                continue
            elif isinstance(value, str) and value.startswith('/'):
                if not any(common in value for common in ['/usr/share', '/usr/bin', '/bin']):
                    path_issues.append(f"{tool_name}: Hardcoded path '{value}' may not exist on all systems")
    
    return path_issues

def main():
    """Main audit function."""
    print("🔍 HATS Security Configuration Audit")
    print("=" * 50)
    
    try:
        config = load_tools_config()
        print(f"✅ Loaded configuration with {len(config.get('tools', {}))} tools")
        
        # Security issues check
        print("\n🚨 CRITICAL SECURITY ISSUES:")
        issues, warnings = check_security_issues(config)
        
        if issues:
            for issue in issues:
                print(f"❌ CRITICAL: {issue}")
        else:
            print("✅ No critical security issues found!")
        
        print("\n⚠️  SECURITY WARNINGS:")
        if warnings:
            for warning in warnings:
                print(f"⚠️  WARNING: {warning}")
        else:
            print("✅ No security warnings!")
        
        # OPSEC compliance check
        print("\n🕵️  OPSEC COMPLIANCE:")
        opsec_issues = check_opsec_compliance(config)
        
        if opsec_issues:
            for issue in opsec_issues:
                print(f"🔍 OPSEC: {issue}")
        else:
            print("✅ Good OPSEC compliance!")
        
        # Path validation
        print("\n📁 PATH VALIDATION:")
        path_issues = validate_paths_and_dependencies(config)
        
        if path_issues:
            for issue in path_issues:
                print(f"📁 PATH: {issue}")
        else:
            print("✅ All paths look good!")
        
        # Summary
        total_issues = len(issues) + len(opsec_issues) + len(path_issues)
        total_warnings = len(warnings)
        
        print(f"\n📊 AUDIT SUMMARY:")
        print(f"   Critical Issues: {len(issues)}")
        print(f"   OPSEC Issues: {len(opsec_issues)}")
        print(f"   Path Issues: {len(path_issues)}")
        print(f"   Warnings: {total_warnings}")
        
        if total_issues == 0:
            print("\n🎉 SECURITY AUDIT PASSED! Configuration is secure.")
            return 0
        else:
            print(f"\n⚠️  SECURITY AUDIT FAILED! {total_issues} issues need attention.")
            return 1
            
    except Exception as e:
        print(f"❌ ERROR: Failed to audit configuration: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
