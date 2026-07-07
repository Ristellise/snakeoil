
import os
import zlib
import sys
import io
import rubymarshal.reader

def _get_encoding_safe(attrs):
    # print(f"DEBUG: _get_encoding called with {attrs}")
    return "latin1"

rubymarshal.reader.Reader._get_encoding = staticmethod(_get_encoding_safe)

# Also patch the read method to avoid the unicode-escape fallback which is dangerous
original_read = rubymarshal.reader.Reader.read

def patched_read(self, in_ivar=False):
    try:
        return original_read(self, in_ivar)
    except UnicodeDecodeError as e:
        # If it fails to decode even with latin1 (shouldn't happen)
        # or if some other decoding fails, we catch it here.
        # However, the original read() has its own try/except.
        raise

# Since original_read has its own try/except for decode, we need to replace the WHOLE read method
# or at least the part that does the decoding.
# But since we forced latin1, it SHOULD NOT reach the Exception block for decoding.
# Unless... the error is NOT in the string decoding?

def extract_scripts(rvdata_path, output_dir):
    if not os.path.exists(output_dir): os.makedirs(output_dir)
    with open(rvdata_path, 'rb') as f:
        try:
            scripts_data = rubymarshal.reader.load(f)
        except Exception as e:
            print(f"Failed to load Marshal data: {e}")
            return

    print(f"Found {len(scripts_data)} entries.")
    for i, script_entry in enumerate(scripts_data):
        if not isinstance(script_entry, list) or len(script_entry) < 3:
            continue
        
        name = script_entry[1]
        code_z = script_entry[2]
        
        if hasattr(name, 'text'): name = name.text
        if hasattr(code_z, 'text'): code_z = code_z.text
        
        if isinstance(name, str): name = name.encode('latin1')
        if isinstance(code_z, str): code_z = code_z.encode('latin1')
        
        if isinstance(name, bytes):
            try:
                # Ruby 1.9 strings often have an encoding. 
                # Our latin1 patch ensures we get the raw bytes in a string.
                # Now we decode from the real intended encoding (Shift-JIS).
                name = name.decode('shift_jis')
            except:
                name = name.decode('utf-8', 'ignore')
        else:
            name = str(name)
        
        if code_z and isinstance(code_z, bytes):
            try:
                code = zlib.decompress(code_z)
                clean_name = "".join([c if c.isalnum() or c in "._-" else "_" for c in name])
                if not clean_name: clean_name = "Empty"
                filename = f"{i:03d}_{clean_name}.rb"
                with open(os.path.join(output_dir, filename), 'wb') as out:
                    out.write(code)
            except Exception as e:
                pass

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python tools/extract_scripts.py <Scripts.rvdata2> <output_dir>")
    else:
        extract_scripts(sys.argv[1], sys.argv[2])
