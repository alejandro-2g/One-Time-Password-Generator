run:
	@echo "Use 'python3 otp.py' with appropriate flags. See README.txt for details."

generate-qr:
	python3 otp.py --generate-qr --secret JBSWY3DPEHPK3PXP --user test@example.com --issuer MyApp

get-otp:
	python3 otp.py --get-otp --secret JBSWY3DPEHPK3PXP

loop-otp:
	python3 otp.py --get-otp --secret JBSWY3DPEHPK3PXP --loop
