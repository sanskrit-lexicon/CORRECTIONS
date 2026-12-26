<?php
// Legacy correction-form handler (archived copy).
// Active correction form lives in https://github.com/sanskrit-lexicon/csl-corrections
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    header('Allow: POST');
    exit('Method Not Allowed');
}

$required = array('entry_dict', 'entry_L', 'entry_hw');
foreach ($required as $key) {
    if (!isset($_POST[$key]) || !is_string($_POST[$key]) || trim($_POST[$key]) === '') {
        http_response_code(400);
        exit('Missing required field.');
    }
}

$outar = array();
// date-time stamp: m/d/Y H:i:s (matches historical cfr.tsv schema)
$outar[] = date('m/d/Y H:i:s');
$columns = array(
    'entry_dict', 'entry_L', 'entry_hw', 'entry_old',
    'entry_new', 'entry_comment', 'entry_email',
);
foreach ($columns as $postkey) {
    if (isset($_POST[$postkey]) && is_string($_POST[$postkey])) {
        $val = $_POST[$postkey];
        // Normalize newlines, tabs, and NUL bytes to preserve single-line TSV format.
        $val = str_replace("\0", '', $val);
        $val = preg_replace('/[\r\n]+/', ' LB ', $val);
        $val = preg_replace('/\t/', '  ', $val);
    } else {
        $val = '';
    }
    $outar[] = $val;
}

$line = implode("\t", $outar) . "\n";
$respDir = 'correction_response';
if (!is_dir($respDir) && !mkdir($respDir, 0755, true) && !is_dir($respDir)) {
    http_response_code(500);
    exit('Storage unavailable.');
}

$filedate = date('Ymd');
$targets = array(
    "$respDir/cfr-$filedate.tsv",
    "$respDir/cfr.tsv",
);
foreach ($targets as $fileout) {
    if (file_put_contents($fileout, $line, FILE_APPEND | LOCK_EX) === false) {
        http_response_code(500);
        exit('Failed to record response.');
    }
}
?>
