import os
import sys
import streamlit.web.cli as stcli

def get_real_path(path):
    """Resolve the path to be absolute relative to the script location."""
    if getattr(sys, 'frozen', False):
        # When running from an executable (PyInstaller)
        bundle_dir = sys._MEIPASS
    else:
        # When running in development
        bundle_dir = os.path.dirname(os.path.abspath(__file__))
    
    return os.path.abspath(os.path.join(bundle_dir, path))

if __name__ == "__main__":
    # Path to the actual streamlit app script
    app_path = get_real_path("master_minds/app.py")
    
    # We set sys.argv to emulate the 'streamlit run app.py' command
    # This correctly tricks Streamlit into running the main script
    sys.argv = [
        "streamlit",
        "run",
        app_path,
        "--global.developmentMode=false",
    ]
    
    # Launch Streamlit through its internal CLI entry point
    sys.exit(stcli.main())
