document.querySelector("form").addEventListener("submit", function(e){

    const email = document.querySelector('input[type="email"]').value;
    const password = document.querySelector('input[type="password"]').value;

    if(email === "" || password === ""){
        e.preventDefault();
        alert("Please fill all fields");
    }

});