let counter = 1;
let min = 1;
let max = 10;

function addHashNav() {
    if (window.location.hash) {
	const checkValue = parseInt(window.location.hash.slice(1));
	if (Number.isInteger(checkValue)) {
	    if (checkValue >= min && checkValue <= max) {
		counter = checkValue;
	    }
	}
    }
    
    document.addEventListener("keydown", (event) => {
	if (event.code === "ArrowRight"
	    || event.code === "ArrowUp"
	    || event.code === "ArrowLeft"
	    || event.code === "ArrowDown") {
	    event.preventDefault();
	}

    })
    document.addEventListener("keyup", (event) => {
	if (event.code === "ArrowRight" || event.code === "ArrowUp") {
	    event.preventDefault();
	    if (counter < max) {
		counter += 1;
		window.location.hash = counter;
	    } 
	}
	if (event.code === "ArrowLeft" || event.code === "ArrowDown") {
	    if (counter > min) {
		counter -= 1;
		window.location.hash = counter;
	    } 
	}
    })
}


