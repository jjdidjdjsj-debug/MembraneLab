import math

def flux(volume_ml, area_cm2, minutes):
    if area_cm2 <= 0 or minutes <= 0 or volume_ml < 0: raise ValueError('Invalid input')
    return 600 * volume_ml / (area_cm2 * minutes)

def rejection(feed, permeate):
    if feed <= 0 or permeate < 0: raise ValueError('Invalid concentration')
    return 100 * (1-permeate/feed)

def mass(molarity, volume_ml, molar_mass):
    if min(molarity, volume_ml, molar_mass)<0: raise ValueError('Invalid input')
    return molarity*volume_ml*molar_mass/1000
