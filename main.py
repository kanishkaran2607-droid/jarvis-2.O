#!/usr/bin/env python3
"""
Jarvis - AI Voice Assistant powered by Python
Supports Tamil-English (Tanglish) language
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from jarvis import JarvisAssistant

def main():
    """Main entry point for Jarvis application"""
    print("=" * 60)
    print("  🤖 JARVIS - AI Voice Assistant (Tanglish Edition)")
    print("=" * 60)
    print("  Powered by Python")
    print("  Languages: Tamil (தமிழ்) & English")
    print("=" * 60)
    print()
    
    try:
        # Initialize and run Jarvis
        jarvis = JarvisAssistant()
        jarvis.run()
    except KeyboardInterrupt:
        print("\n\n👋 Thank you for using Jarvis! Goodbye!")
    except ImportError as e:
        print(f"❌ Error: Missing required package - {e}")
        print("\nPlease install required packages:")
        print("  pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        print("Please check your configuration and try again.")

if __name__ == "__main__":
    main()
