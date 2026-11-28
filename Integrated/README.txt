The only files that must be downloaded to run the touchless game controller (TGC) are testing_controllermdoel.py, gameController.py, best.pt, requirements.txt, & gesture_random_forest.pkl. All other files were used to create and train the current LLM model used by testing_controller.py and are unnecessary to download. 

TO USE THE TGC A CAMERA IS NECESSARY. 720p 60fps CAMERA IS THE RECOMMENDED MINIMUM RESOLUTION AND FRAMERATE FOR OPTIMAL USE. 30fps CAMERAS WILL STILL WORK BUT HAVE ORE INPUT DELAY.
TOUCHLESS GAME CONTROLLER DOESN'T PUT MUCH LOAD ON THE PROCESSOR AND CAN BE RUN WELL ON A DINGY LAPTOP.

    TGC CAPABILITIES

Currently, TGC is capable of fully simulating a PS1 controller. It is capable of performing all modern controller inputs outside of joystick directional inputs.


    RUNNING TOUCHLESS GAME CONTROLLER

    BEFORE running any scripts create a venv(virtual environment) and install all from requirements.txt using "pip install -r requirements.txt" in the console.

    To run the TGC simply run testing_controller.py with a camera connected to your computer after installing the package from requirements.txt. This will open the Gesture Controller window. Hold your hand straight up with your palm facing the camera directly in the center of the window.

    DEFAULT CONTROLS

    Each face button input is mapped to a specific finger (outside of the thumb) touching the palm when the thumb is in the neutral position. 
    The shoulder and trigger buttons are mapped to specific fingers touching the palm when the thumb is crossed over the palm (called shift in the config menu).
    Position of the CENTER of your hand in the Gesture Controller window controls d-pad inputs. The white circle is the input dead zone. The red lines the right and left d-pad inputs and the blue lines the up and down d-pad inputs.
    For the start button do a thumbs up and for the select button do a thumbs down.

    SETTINGS

The ☰ button in the top left opens a slider menu to change the size of the white circle dead zone. The Config Menu button in the top right opens a menu that lets you remap every input from the TGC to whatever controller input you want.

    TIPS AND TRICKS

    TGC only functions properly when tracking ONE hand, be sure there is only one hand in frame. 
    Good lighting is recommended for optimal hand tracking.
    The 'Prediction:' text in the top left displays what hand gesture the TGC is reading on the screen. More information about its predictions is displayed in the console while it's running. For casual use just ignore it.
    The optimal size for the white circle dead zone will depend on your camera and the distance from your hand to the camera. If you have steady hands a small white circle is best for quick directional inputs.
    The default settings will cause specific combined inputs to be practically impossible to perform. It's recommended to map the controls for whatever game is being played.
    The best "neutral" position is fingers pointing directly up and thumb slightly out with the palm facing the camera directly. The palm should always be facing the camera and not be tilted in ANY direction. TGC is much more likely to misread an input if the hand is tilted in any other direction.
    TGC simulates an Xbox 360 controller specifically so it can be used to play any game that is compatible with said controller. However, it is unable to do any joystick inputs so keep that in mind.
    Having the Gesture Controller visible when playing a game with the TGC makes it a lot easier to use. 
    TGC can be used to play modern and classic fighting games. DON'T. Save yourself the hand cramps.

