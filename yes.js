const fboData = {{ fbo_data | tojson }};

function updateFields() {
    const fboName = document.getElementById('fbo_name').value;
    const location = document.getElementById('location');
    const district = document.getElementById('district');
    const zone = document.getElementById('zone');

    if (fboName && fboData[fboName]) {
        location.value = fboData[fboName].Location;
        district.value = fboData[fboName].District;
        zone.value = fboData[fboName].Zone;
    } else {
        location.value = '';
        district.value = '';
        zone.value = '';
    }
}
