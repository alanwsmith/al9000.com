use walkdir::WalkDir;
use std::ffi::OsStr;
use std::path::PathBuf;

pub fn get_filtered_dir(path: &PathBuf) -> Vec<PathBuf> {
    WalkDir::new(path)
        .into_iter()
        .filter_map(|entry| entry.ok())
        .map(|entry| entry.into_path())
        .filter(|path| path.is_file())
        .filter(|path| path.extension() != Some(OsStr::new("rs")))
        .filter(|path| path.file_name() != Some(OsStr::new(".DS_Store")))
        .collect::<Vec<_>>()
}
