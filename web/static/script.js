function loggedinn() {
    if (localStorage.getItem("loggedin")) {
        
    } else {
        window.location.href = "/login_page";
    }
}
function logout() {
    localStorage.setItem("loggedin", "false");
    window.location.href = "/logout";
}
function display_username(id) {
    const username = localStorage.getItem("username");
    document.getElementById(id).textContent = username;
}
loggedinn();