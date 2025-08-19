import pyotp
import qrcode
import argparse
import time

def generate_qr(secret, user_id, issuer='MyApp'):
    uri = pyotp.totp.TOTP(secret).provisioning_uri(name=user_id, issuer_name=issuer)
    img = qrcode.make(uri)
    img.save('qrcode.png')
    print(f"QR Code saved to qrcode.png\nURI: {uri}")

def get_otp(secret, loop=False):
    totp = pyotp.TOTP(secret)
    if loop:
        while True:
            print(f"OTP: {totp.now()}")
            time.sleep(30)
    else:
        print(f"OTP: {totp.now()}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--generate-qr', action='store_true', help='Generate QR code')
    parser.add_argument('--get-otp', action='store_true', help='Get TOTP')
    parser.add_argument('--secret', required=True, help='Base32 Secret Key')
    parser.add_argument('--user', help='User ID (email or name)')
    parser.add_argument('--issuer', default='MyApp', help='Issuer name (optional)')
    parser.add_argument('--loop', action='store_true', help='Run OTP printing in a loop')
    
    
    args = parser.parse_args()

    if args.generate_qr:
        if not args.user:
            print("Error: --user is required with --generate-qr")
            return
        generate_qr(args.secret, args.user)
    elif args.get_otp:
        get_otp(args.secret, args.loop)
    else:
        print("No action specified. Use --generate-qr or --get-otp.")

if __name__ == '__main__':
    main()
