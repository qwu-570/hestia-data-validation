const { readFileSync, writeFileSync } = require("fs");
const { resolve, join } = require("path");

const ROOT = resolve(join(__dirname, "../"));
const encoding = "UTF-8";
const version = require(join(ROOT, "package.json")).version;

const PYTHON_VERSION_PATH = resolve(
  join(ROOT, "hestia_earth", "validation", "version.py")
);
writeFileSync(
  PYTHON_VERSION_PATH,
  readFileSync(PYTHON_VERSION_PATH, encoding).replace(
    /VERSION\s=\s\"[\d\-a-z\.]+\"/,
    `VERSION = "${version}"`
  ),
  encoding
);

const JS_VERSION_PATH = resolve(join(ROOT, "src", "version.ts"));
writeFileSync(
  JS_VERSION_PATH,
  readFileSync(JS_VERSION_PATH, encoding).replace(
    /\'[\d\-a-z\.]+\'/,
    `'${version}'`
  ),
  encoding
);
