#!/usr/bin/env python3
"""
╔════════════════════════════════════════════════════════════════════════════╗
║                    BRCA ML PROJECT - SETUP VERIFICATION                    ║
║                         Dependency Checker Script                          ║
╚════════════════════════════════════════════════════════════════════════════╝

Description:
    Verifies that all required Python packages are installed before running
    the BRCA Machine Learning project. This ensures a smooth execution of the
    Jupyter notebook and prevents runtime errors due to missing dependencies.

Author: GUENNA Ikram
Supervisor: Pr. KALLOUBI Fahd
Project: Breast Cancer Classification using Machine Learning

Usage:
    python verify_setup.py

Exit Codes:
    0 - All dependencies installed successfully
    1 - One or more dependencies missing
"""

import sys
import platform
from importlib import import_module
from typing import Dict, List, Tuple

# ANSI color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_header():
    """Print the script header with project information."""
    print(Colors.BOLD + "=" * 80 + Colors.ENDC)
    print(Colors.HEADER + Colors.BOLD + 
          "        BRCA ML PROJECT - DEPENDENCY VERIFICATION        " + 
          Colors.ENDC)
    print(Colors.BOLD + "=" * 80 + Colors.ENDC)
    print(f"\n{Colors.OKCYAN}Project:{Colors.ENDC} Breast Cancer Classification")
    print(f"{Colors.OKCYAN}Author:{Colors.ENDC} GUENNA Ikram")
    print(f"{Colors.OKCYAN}Supervisor:{Colors.ENDC} Pr. KALLOUBI Fahd")
    print(f"\n{Colors.OKCYAN}System Information:{Colors.ENDC}")
    print(f"  • Python Version: {platform.python_version()}")
    print(f"  • Platform: {platform.system()} {platform.release()}")
    print(f"  • Architecture: {platform.machine()}")
    print(Colors.BOLD + "=" * 80 + Colors.ENDC)

def check_dependencies() -> Tuple[List[str], List[str]]:
    """
    Check if all required packages are installed.
    
    Returns:
        Tuple[List[str], List[str]]: Lists of installed and missing packages
    """
    REQUIRED_PACKAGES: Dict[str, str] = {
        'pandas': 'pandas',
        'numpy': 'numpy',
        'sklearn': 'scikit-learn',
        'matplotlib': 'matplotlib',
        'seaborn': 'seaborn',
        'torch': 'torch',
        'mlflow': 'mlflow',
        'jupyter': 'jupyter',
    }
    
    missing = []
    installed = []
    
    print(f"\n{Colors.OKBLUE}Checking dependencies...{Colors.ENDC}\n")
    
    for import_name, package_name in REQUIRED_PACKAGES.items():
        try:
            module = import_module(import_name)
            version = getattr(module, '__version__', 'unknown')
            status = f"{Colors.OKGREEN}✓{Colors.ENDC} {package_name:20} {Colors.OKCYAN}(v{version}){Colors.ENDC}"
            installed.append(status)
            print(status)
        except ImportError:
            status = f"{Colors.FAIL}✗{Colors.ENDC} {package_name:20} {Colors.WARNING}NOT INSTALLED{Colors.ENDC}"
            missing.append(package_name)
            print(status)
    
    return installed, missing

def print_results(installed: List[str], missing: List[str]) -> int:
    """
    Print the verification results and return appropriate exit code.
    
    Args:
        installed: List of installed package messages
        missing: List of missing package names
        
    Returns:
        int: Exit code (0 for success, 1 for failure)
    """
    print("\n" + Colors.BOLD + "=" * 80 + Colors.ENDC)
    
    if missing:
        print(f"{Colors.FAIL}{Colors.BOLD}❌ VERIFICATION FAILED{Colors.ENDC}")
        print(Colors.BOLD + "=" * 80 + Colors.ENDC)
        print(f"\n{Colors.WARNING}Missing packages ({len(missing)}):{Colors.ENDC}")
        for pkg in missing:
            print(f"  • {pkg}")
        
        print(f"\n{Colors.OKBLUE}{Colors.BOLD}INSTALLATION INSTRUCTIONS:{Colors.ENDC}")
        print(Colors.BOLD + "-" * 80 + Colors.ENDC)
        print(f"\n{Colors.OKGREEN}Option 1 - Install all dependencies at once:{Colors.ENDC}")
        print(f"  {Colors.OKCYAN}pip install -r requirements.txt{Colors.ENDC}")
        
        print(f"\n{Colors.OKGREEN}Option 2 - Install missing packages individually:{Colors.ENDC}")
        print(f"  {Colors.OKCYAN}pip install {' '.join(missing)}{Colors.ENDC}")
        
        print(f"\n{Colors.OKGREEN}Option 3 - Using conda (if preferred):{Colors.ENDC}")
        print(f"  {Colors.OKCYAN}conda install {' '.join(missing)}{Colors.ENDC}")
        
        print("\n" + Colors.BOLD + "=" * 80 + Colors.ENDC)
        print(f"\n{Colors.WARNING}After installation, run this script again to verify.{Colors.ENDC}\n")
        return 1
    
    else:
        print(f"{Colors.OKGREEN}{Colors.BOLD}✅ ALL DEPENDENCIES INSTALLED SUCCESSFULLY!{Colors.ENDC}")
        print(Colors.BOLD + "=" * 80 + Colors.ENDC)
        print(f"\n{Colors.OKGREEN}Summary:{Colors.ENDC}")
        print(f"  • Total packages checked: {len(installed)}")
        print(f"  • All packages installed: {Colors.OKGREEN}✓{Colors.ENDC}")
        print(f"  • Ready to run: {Colors.OKGREEN}✓{Colors.ENDC}")
        
        print(f"\n{Colors.OKBLUE}{Colors.BOLD}NEXT STEPS:{Colors.ENDC}")
        print(Colors.BOLD + "-" * 80 + Colors.ENDC)
        
        steps = [
            ("1. Launch Jupyter Notebook", "jupyter notebook BRCA_ML_Project_CORRECTED.ipynb"),
            ("2. Run all cells in the notebook", "Ctrl+A then Shift+Enter (or Cell → Run All)"),
            ("3. View MLflow experiments", "mlflow ui (then open http://localhost:5000)"),
            ("4. Check generated reports", "reports/RAPPORT_FINAL.txt"),
            ("5. View visualizations", "reports/figures/*.png"),
        ]
        
        for step, command in steps:
            print(f"\n{Colors.OKGREEN}{step}:{Colors.ENDC}")
            print(f"  {Colors.OKCYAN}{command}{Colors.ENDC}")
        
        print("\n" + Colors.BOLD + "=" * 80 + Colors.ENDC)
        print(f"{Colors.OKGREEN}🚀 You're all set! Happy machine learning!{Colors.ENDC}\n")
        return 0

def main():
    """Main execution function."""
    try:
        print_header()
        installed, missing = check_dependencies()
        exit_code = print_results(installed, missing)
        sys.exit(exit_code)
    
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}⚠️  Verification interrupted by user.{Colors.ENDC}\n")
        sys.exit(130)
    
    except Exception as e:
        print(f"\n{Colors.FAIL}❌ An unexpected error occurred:{Colors.ENDC}")
        print(f"{Colors.WARNING}{str(e)}{Colors.ENDC}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
