const socket = io();

socket.on('sensor_update', data => {
    document.getElementById('data').innerText = data.nox || '--';
});

socket.on('controller_update', state => {
    document.getElementById('controller').innerText = JSON.stringify(state, null, 2);
});
