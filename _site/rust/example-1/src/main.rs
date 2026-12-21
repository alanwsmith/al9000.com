pub mod filter_dir;

use std::path::PathBuf;

fn main() {
    let dir = PathBuf::from("sample-dir");
    let files = filter_dir::get_filtered_dir(&dir);
    dbg!(&files);
}


