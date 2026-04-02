echo "Создаю testfile.sh..."
cat > testfile.sh << 'EOF'
#!/bin/bash
echo "Это testfile.sh"
EOF
chmod +x testfile.sh
echo "Длинный список файлов в текущем каталоге:"
ls -l
echo "Скрипт завершён."
