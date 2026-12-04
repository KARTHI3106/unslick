# Release note example

Target release: 2.7

## Draft to edit

All failed uploads retry automatically in 2.7.

## Evidence supplied for the exercise

This fictional patch is the change included in 2.7.

```diff
diff --git a/upload-policy.ts b/upload-policy.ts
--- a/upload-policy.ts
+++ b/upload-policy.ts
@@ -9,3 +9,4 @@
 export function automaticRetriesAfterFailure(sizeMB: number): number {
-  return 0;
+  if (sizeMB > 50) return 0;
+  return 2;
 }
```

Zero automatic retries means the operator retries the upload manually. The following test excerpt documents the intended boundary. The exercise supplies no test-run result.

```typescript
// upload-policy.test.ts
expect(automaticRetriesAfterFailure(50)).toBe(2);
expect(automaticRetriesAfterFailure(51)).toBe(0);
```
