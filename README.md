This script is written to conveniently export all chat message made by a single player during a match.
Since Valve deactivated the implementation of chat data in demos, this can no longer work with demos from Valve Official Servers.
However faceit and other 3rd party services still include these events in their demo.

Usage:
Make sure you have all required libraries installed and on the latest version:
python3 -m pip install demoparser2 pathlib (--upgrade)
      
After that you can simply run the script from your command line.
Make sure to double escape backslashes if your folderpath contains spaces and you are on windows!
