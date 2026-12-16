let s = {};

export const b = { init: "addSpellCheck" };


export async function addSpellCheck() {
    if (window.location.hostname === "localhost") {
	const el = document.querySelector(".templates");
	el.hidden = false;
	const payload = document.querySelector(".payload");
	payload.contentEditable = true;
    }
}

export async function toggleSpellCheck(_, __, ___) {
    const payload = document.querySelector(".payload");
    if (payload.contentEditable === "false") {
	payload.contentEditable = true;
    } else {
	payload.contentEditable = false;
    }
    console.log(payload);
}

