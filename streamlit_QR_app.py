#Streamlit app for QR Code generator
#To run, go to command line and run:
# streamlit run this_filename.py
#Must first run pip install streamlit if needed

import streamlit as st
import qrcode
from io import BytesIO

#Add title
st.sidebar.title('Customize your QR Code')

fill_color = st.sidebar.color_picker('Pick a QR Code Color', "#0C1CB3") # Default Black
back_color = st.sidebar.color_picker('Pick a Background Color', "#C05353") # Default White
st.title('Custom QR Code Generator :rocket:')

#Add App description
with st.expander("App Description"):
    st.write("""
    This app allows you to generate QR Codes for any url or any text string you want to encode.  QR Codes are generated using the [qrcode](https://pypi.org/project/qrcode/) python package.
    
    POC: Your Name, first.last@nps.edu
    """)

#Add text input
text = st.text_input(label='Enter Text or URL to encode as QR Code')

# Encoding data using qrcode.make() function
if text:
    #Create the qrcode image object
    qr = qrcode.QRCode(
        version=1, # size of the QR code (1 is smallest)
        error_correction=qrcode.constants.ERROR_CORRECT_H, # High error correction
        box_size=10, # size of each "pixel"
        border=4,    # thickness of the border
    )
    
    qr.add_data(text)
    qr.make(fit=True)
    
    qr_img = qr.make_image(fill_color=fill_color, back_color=back_color)

    #Extract the actual image, a PIL.Image object
    img = qr_img._img
    
    #Display the QR Code in the app
    st.write(f'QR Code generated for **{text}**:')
    st.image(img)
    
    #Also create a BytesIO version of the image
    #This is needed so streamlit can download the image
    buf = BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    
    # Add a download button
    st.download_button(
        label="Download Custom QR Code",
        data=byte_im,
        file_name="custom_qrcode.png",
        mime="image/png"
    )

