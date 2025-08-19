# OTP Project - Google Authenticator Compatible

## Overview
This program implements a Time-Based One-Time Password (TOTP) generator that works with Google Authenticator. It has two main features:

1. `--generate-qr`: Generates a QR code image containing the URI needed to set up a TOTP entry in Google Authenticator.
2. `--get-otp`: Prints the OTP code for the current 30-second interval. Can optionally loop every 30 seconds.

## Requirements
- Python 3.x
- Install required packages using:
  pip install pyotp qrcode[pil]

## How to Run with Makefile 
- In the terminal type: 
    - "make run" : to show help 
    - "make generate-qr" : generates a qr code 
    - "make get-otp" : to generate a single OTP 
    - "make loop-otp" : to loop and print OTPs every 30 seconds


## Assumptions
- Output QR image is always named `qrcode.png`.
- Default issuer is "MyApp" if not specified.
- OTPs are 6 digits and refresh every 30 seconds.

## Source Format Info
This project follows the URI format as described in the official Google Authenticator documentation:
https://github.com/google/google-authenticator/wiki/Key-Uri-Format
