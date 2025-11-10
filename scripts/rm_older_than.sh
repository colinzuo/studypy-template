
reference_dir="$1"
ref_timestamp=$(stat -c %Y "./$reference_dir")

echo ref_timestamp $ref_timestamp

find ./ -type d \
  -not -path "./$reference_dir" \
  -exec sh -c '
    for dir do
      dir_timestamp=$(stat -c %Y "$dir")
      if [ $dir_timestamp -lt '$ref_timestamp' ]; then
        echo "rm -rf $dir"
        rm -rf "$dir"
      fi
    done
  ' sh {} +
