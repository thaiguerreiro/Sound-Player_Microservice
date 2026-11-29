from flask import Flask,jsonify
import pygame

pygame.mixer.init()
app = Flask(__name__)

# Sound requests and corresponding files
SOUNDS = {
    'Victory':"WAV files/Victory.wav",
    'GameOver':"WAV files/GameOver.wav",
    'Click':"WAV files/Click.wav",
    'Ding':"WAV files/Ding.mp3",
    'Error':"WAV files/Error.wav",
    'Success':"WAV files/Success.wav"
}

VOLUME = 1

def errorResponse(err):
    return jsonify({'error': f'{err}'}), 400

def successResponse(msg):
    return  jsonify({'message': f'{msg}'}), 200

# Plays sound based on key in Sounds disctonary
@app.route('/playSound/<soundRequest>', methods=['GET'])
def playSound(soundRequest):
    validNames = list(SOUNDS.keys())
    if soundRequest not in validNames:
        return errorResponse('Invalid sound request!')
    else:
        soundPath = SOUNDS[soundRequest]
        sound = pygame.mixer.Sound(soundPath)
        sound.set_volume(VOLUME)
        sound.play()
        successMsg = f'Sound {soundRequest} at volume {VOLUME} played successfully!'
        return successResponse(successMsg)

# Sets the volume for all future playSound calls
@app.route('/setVolume/<volumeArg>', methods=['POST'])
def setVolume(volumeArg):
    global VOLUME
    try:
        newVolume = float(volumeArg)
    except ValueError:
        return errorResponse('Volume must be a number!')
    if newVolume < 0:
        return errorResponse('Volume too low, must be >= 0!')
    if newVolume > 1:
         return errorResponse('Volume too high, must be <= 1!')
    VOLUME = newVolume
    return successResponse(f'Volume set to {VOLUME} successfully!')