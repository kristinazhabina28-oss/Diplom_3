_JS_DND = """
const source = arguments[0];
const target = arguments[1];
const dataTransfer = new DataTransfer();

function fire(el, type) {
    const event = new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer});
    el.dispatchEvent(event);
}

fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


def drag_and_drop(driver, source, target):
    driver.execute_script(_JS_DND, source, target)
