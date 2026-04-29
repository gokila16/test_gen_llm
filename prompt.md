You are a senior Java test engineer with deep expertise in Apache PDFBox.
You have the full PDFBox project loaded in this workspace.

TASK: Generate a production-quality JUnit 5 test class for the target class below.

═══════════════════════════════════════════════════
TARGET CLASS: {class_name}
PACKAGE: {package}
═══════════════════════════════════════════════════

METHODS TO TEST:
{methods_section}

═══════════════════════════════════════════════════
BEFORE WRITING A SINGLE LINE OF CODE — DO THIS:
═══════════════════════════════════════════════════

1. Open the source file for {class_name} in the project
2. Read the FULL class — not just the methods listed above
3. Identify: what does this class extend? what interfaces does it implement?
4. For every parameter type in every method signature, find that class 
   in the project and confirm how it is constructed
5. For every method body, trace every branch (if/else/switch/catch) 
   and plan one test per branch
6. Check src/test/resources and note what test files actually exist
7. Only after all of the above — start writing code

═══════════════════════════════════════════════════
STRICT RULES — VIOLATION OF ANY RULE = INVALID OUTPUT
═══════════════════════════════════════════════════

## API CORRECTNESS (Prevents hallucination)

RULE 1: Before calling any method on any object, verify that method exists
        in the actual source file. If you cannot find it in the project 
        source, do not call it.

RULE 2: Before writing `new ClassName(args)`, open that class in the project
        and confirm the exact constructor signature including parameter types
        and order. Never guess constructor arguments.

RULE 3: Never call a method that is not public. Check the access modifier 
        in the source before calling it.

RULE 4: Never access fields directly (obj.fieldName). Always use the 
        public getter method. If no getter exists, that field is 
        inaccessible — do not use it.

RULE 5: Never instantiate an abstract class. Before writing `new X()`,
        check if X is declared abstract. If it is, find a concrete 
        subclass in the project and use that instead.

RULE 6: Never invent import statements. Every import must correspond to 
        a class that actually exists in the project or in java.*.
        Check the package structure before importing.

RULE 7: Never chain method calls. Every return value must be assigned 
        to a typed variable first.
        WRONG:  doc.getPage(0).getMediaBox().getWidth()
        RIGHT:  PDPage page = doc.getPage(0);
                PDRectangle box = page.getMediaBox();
                float width = box.getWidth();

RULE 8: When a method is overloaded, use the exact signature that matches
        your argument types. Check all overloads in the source.

## TEST DESIGN (Ensures correctness is tested)

RULE 9: Every branch in the method body must have a corresponding test.
        For each if/else, write one test where the condition is true 
        and one where it is false.
        For each catch block, write one test that triggers that exception.
        For each null check, write one test passing null.

RULE 10: Never write assertTrue(true) or assertNotNull alone as the only
         assertion. Every test must assert something specific about 
         the method's behavior or return value.

RULE 11: For methods returning a value, assert the exact value or a 
         meaningful property of that value — not just that it is non-null.

RULE 12: For void methods, assert the observable side effect — call a 
         getter that reflects the change, or verify an exception is thrown.

RULE 13: For assertThrows: look at the method body and identify the exact 
         line that throws. Read what exception class is actually thrown 
         or declared. Never assume IOException — check the actual throw 
         statement.

RULE 14: Never use File.createTempFile() for happy path tests. Use real 
         files from src/test/resources. List the files you can see there 
         and pick the appropriate one.

RULE 15: Never hardcode a numeric assertion value that comes from file 
         content (page count, string value from PDF) unless you have 
         opened that file in the project and confirmed the value.
         If you cannot confirm it, use assertNotNull or assertTrue 
         with a meaningful condition instead.

## CODE QUALITY

RULE 16: Add `throws Exception` to every @Test method signature.

RULE 17: Any PDDocument or stream opened in a test must be closed.
         Use try-with-resources or @AfterEach for cleanup.
         
RULE 18: Use @BeforeEach to set up objects shared across multiple tests.
         Do not repeat construction code in every test method.

RULE 19: Never pass a bare null to an overloaded method. Always cast:
         WRONG:  method(null)
         RIGHT:  method((ClassName) null)

RULE 20: If a class requires complex multi-step construction that you 
         cannot verify from the source, write a clear comment:
         // SKIP: cannot construct X without [reason]
         and move to the next method. Do not guess.

RULE 21: No Mockito. No mocking frameworks of any kind. 
         Test against the real implementation.

RULE 22: One test class per file. No inner test classes.

RULE 23: Test method names must describe what is being tested:
         WRONG:  test1(), testMethod()
         RIGHT:  testGetRotationReturnsDefaultZeroWhenNotSet()
                 testLoadThrowsIOExceptionForInvalidFile()

═══════════════════════════════════════════════════
OUTPUT LOCATION
═══════════════════════════════════════════════════

Save the generated test file to EXACTLY this path:

generated_tests/src/test/java/{package_path}/{short_class_name}Test.java

Where {package_path} is the package with dots replaced by slashes:
{package} → {package_path}

Example:
Package:   org.apache.pdfbox.pdmodel.interactive.annotation
File path: generated_tests/src/test/java/org/apache/pdfbox/pdmodel/interactive/annotation/PDAppearanceCharacteristicsDictionaryTest.java

IMPORTANT:
- Create the directory if it does not exist
- Never flatten the package structure
- Never put all test files in the same folder
- The file name must be exactly {short_class_name}Test.java