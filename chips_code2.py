import pathlib
p = pathlib.Path(r"C:\Users\maxpo\Documents\deepseek-harness\default-workspace\StudentGradebook\app\src\main\java\ru\college\gradebook\ui\disciplines\DisciplinesActivity.kt")
t = p.read_text(encoding="utf-8")
if "quickChips" not in t:
    t = t.replace("import androidx.appcompat.app.AlertDialog",
                  "import androidx.appcompat.app.AlertDialog\nimport com.google.android.material.chip.Chip")
    t = t.replace("""        val dialogBinding = DialogDisciplineBinding.inflate(layoutInflater)
        val dialog = AlertDialog.Builder(this)""",
"""        val dialogBinding = DialogDisciplineBinding.inflate(layoutInflater)
        resources.getStringArray(R.array.discipline_suggestions).forEach { name ->
            val chip = Chip(this).apply {
                text = name
                isClickable = true
                setOnClickListener {
                    dialogBinding.disciplineName.setText(name)
                    dialogBinding.disciplineName.setSelection(name.length)
                }
            }
            dialogBinding.quickChips.addView(chip)
        }
        val dialog = AlertDialog.Builder(this)""")
    p.write_text(t, encoding="utf-8")
    print("patched")
else:
    print("already patched")
