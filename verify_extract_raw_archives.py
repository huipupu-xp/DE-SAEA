"""Verify downloaded FullIQ raw archives; optionally extract without overwriting.

Uses only Python's standard library. Does not run any optimizer or simulator.
Example: python verify_extract_raw_archives.py --manifest RAW_RELEASE_MANIFEST.json
         --archives downloads --destination raw --extract
Without --extract, verifies the available ZIPs and their complete member hashes.
Missing planned parts are reported and prevent a completeness claim.
"""
import argparse
import hashlib
import json
import os
import shutil
import zipfile
from pathlib import Path, PurePosixPath


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        while data := f.read(4 * 1024**2):
            h.update(data)
    return h.hexdigest()


def safe_path(name):
    p = PurePosixPath(name)
    if not name or '\\' in name or ':' in name or p.is_absolute():
        raise ValueError('Unsafe archive member path')
    if any(x in ('', '.', '..') or x.endswith((' ', '.')) for x in name.split('/')):
        raise ValueError('Unsafe archive member component')
    return p


def run(manifest_path, archives, destination, extract=False):
    manifest = json.loads(manifest_path.read_text('utf-8-sig'))
    assert manifest['all_members_verified'] and manifest['new_solves'] == 0
    rows = manifest['archives']
    names = [r['archive'] for r in rows]
    assert len(names) == len(set(names))
    destination = destination.resolve()
    if extract:
        destination.mkdir(parents=True, exist_ok=True)
        required = sum(r['raw_bytes'] for r in rows if (archives / r['archive']).is_file())
        if shutil.disk_usage(destination).free < required:
            raise RuntimeError('Insufficient free space for conservative extraction bound')
    result = {'scope': str(manifest_path.name), 'mode': 'extract' if extract else 'verify',
              'verified': [], 'missing': [], 'new_scientific_solves': 0}
    for row in rows:
        name = row['archive']
        assert safe_path(name).name == name and name.endswith('.zip')
        archive = archives / name
        if not archive.is_file():
            result['missing'].append(name)
            continue
        assert archive.stat().st_size == row['archive_bytes'], name
        assert digest(archive) == row['archive_sha256'], name
        with zipfile.ZipFile(archive) as z:
            entries = z.infolist()
            assert len({e.filename.casefold() for e in entries}) == len(entries)
            for e in entries:
                safe_path(e.filename)
                assert not e.is_dir() and (e.external_attr >> 16) & 0o170000 != 0o120000
            meta_bytes = z.read('PART_MANIFEST.json')
            meta = json.loads(meta_bytes)
            members = meta['files']
            assert len(members) == row['file_count']
            assert sum(m['bytes'] for m in members) == row['raw_bytes']
            assert set(z.namelist()) == {'PART_MANIFEST.json'} | {m['zip_path'] for m in members}
            for m in members:
                rel = safe_path(m['zip_path'])
                assert rel.parts[0] == meta['label']
                target = destination.joinpath(*rel.parts)
                assert target.resolve().is_relative_to(destination)
                if extract and target.exists():
                    assert target.is_file() and target.stat().st_size == m['bytes']
                    assert digest(target) == m['sha256'], 'Existing file differs; preserved'
                h = hashlib.sha256()
                total = 0
                output = None
                temporary = target.with_name(target.name + '.extracting')
                try:
                    if extract and not target.exists():
                        target.parent.mkdir(parents=True, exist_ok=True)
                        output = temporary.open('xb')
                    with z.open(m['zip_path']) as f:
                        while data := f.read(4 * 1024**2):
                            h.update(data)
                            total += len(data)
                            if output is not None:
                                output.write(data)
                    assert total == m['bytes'] and h.hexdigest() == m['sha256'], m['zip_path']
                finally:
                    if output is not None:
                        output.close()
                if output is not None:
                    assert not target.exists()
                    # Windows rename refuses an existing target; POSIX link is exclusive.
                    if os.name == 'nt':
                        temporary.rename(target)
                    else:
                        os.link(temporary, target)
                        temporary.unlink()
            if extract:
                receipt = destination / 'archive_manifests' / (name + '.members.json')
                receipt.parent.mkdir(parents=True, exist_ok=True)
                if receipt.exists():
                    assert receipt.read_bytes() == meta_bytes
                else:
                    with receipt.open('xb') as f:
                        f.write(meta_bytes)
        result['verified'].append({'name': name, 'sha256': row['archive_sha256'],
                                   'members': row['file_count'], 'all_members_match': True})
        print(name, 'PASS', flush=True)
    result['complete_for_manifest'] = not result['missing']
    result['entire_study_publication_complete'] = False
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest', type=Path, required=True)
    p.add_argument('--archives', type=Path, required=True)
    p.add_argument('--destination', type=Path, default=Path('raw'))
    p.add_argument('--extract', action='store_true')
    p.add_argument('--report', type=Path, default=Path('raw_download_check.json'))
    args = p.parse_args()
    outcome = run(args.manifest, args.archives, args.destination, args.extract)
    args.report.write_text(json.dumps(outcome, indent=2), encoding='utf-8')
    print(json.dumps({'verified_parts': len(outcome['verified']),
                      'missing_parts': outcome['missing']}, indent=2))

