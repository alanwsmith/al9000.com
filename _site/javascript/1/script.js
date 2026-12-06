let counter = 1;
let min = 1;
let max = 10;

function addHashNav() {
    document.addEventListener("keyup", (event) => {
	if (event.code === "ArrowRight") {
	    if (counter < max) {
		counter += 1;
		window.location.hash = counter;
	    } 
	}
	if (event.code === "ArrowLeft") {
	    if (counter > min) {
		counter -= 1;
		window.location.hash = counter;
	    } 
	}
    })
}

