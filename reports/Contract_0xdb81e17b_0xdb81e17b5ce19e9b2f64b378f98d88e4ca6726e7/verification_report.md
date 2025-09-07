# OpenZeppelin Verification Report

## Summary
Contract: Silo (0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7)

- **Total OpenZeppelin files analyzed:** 33
- **Files matching reference:** 11
- **Files with differences:** 22

## Detailed Results

| Status | File | Version | Result |
|--------|------|---------|--------|
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/IERC20.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-IERC20-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/ERC20.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-ERC20-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/utils/SafeERC20.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-utils-SafeERC20-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/extensions/IERC20Permit.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-extensions-IERC20Permit-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/extensions/ERC20Permit.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-extensions-ERC20Permit-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/extensions/IERC20Metadata.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-extensions-IERC20Metadata-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC721/IERC721.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC721-IERC721-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Nonces.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Address.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-Address-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/StorageSlot.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-StorageSlot-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/ShortStrings.sol` | v5.0.0 | No differences |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Context.sol` | v5.0.1 | No differences |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Strings.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/cryptography/ECDSA.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-cryptography-ECDSA-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/cryptography/EIP712.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-cryptography-EIP712-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/cryptography/MessageHashUtils.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-cryptography-MessageHashUtils-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/introspection/IERC165.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-introspection-IERC165-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/math/SignedMath.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-math-SignedMath-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/math/Math.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-math-Math-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/math/SafeCast.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-math-SafeCast-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC20.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/draft-IERC6093.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-draft-IERC6093-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC721.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC1363.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-IERC1363-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC5267.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC4626.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-IERC4626-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC165.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/token/ERC20/ERC20Upgradeable.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-upgradeable-5-contracts-token-ERC20-ERC20Upgradeable-sol) |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/token/ERC20/extensions/ERC20PermitUpgradeable.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-upgradeable-5-contracts-token-ERC20-extensions-ERC20PermitUpgradeable-sol) |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/proxy/utils/Initializable.sol` | v5.0.0 | No differences |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/utils/ContextUpgradeable.sol` | v5.0.1 | No differences |
| ✓ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/utils/NoncesUpgradeable.sol` | v5.0.0 | No differences |
| ⚠️ | `sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/utils/cryptography/EIP712Upgradeable.sol` | v5.0.0 | [View Differences](#differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-upgradeable-5-contracts-utils-cryptography-EIP712Upgradeable-sol) |

## Detailed Differences

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/IERC20.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-IERC20-sol"></a>
```
--- reference+++ local@@ -4,7 +4,7 @@ pragma solidity ^0.8.20;
 /**
- * @dev Interface of the ERC20 standard as defined in the EIP.
+ * @dev Interface of the ERC-20 standard as defined in the ERC.
  */
 interface IERC20 {
     /**
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/ERC20.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-ERC20-sol"></a>
```
--- reference+++ local@@ -23,12 +23,12 @@  *
  * We have followed general OpenZeppelin Contracts guidelines: functions revert
  * instead returning `false` on failure. This behavior is nonetheless
- * conventional and does not conflict with the expectations of ERC20
+ * conventional and does not conflict with the expectations of ERC-20
  * applications.
  *
  * Additionally, an {Approval} event is emitted on calls to {transferFrom}.
  * This allows applications to reconstruct the allowance for all accounts just
- * by listening to said events. Other implementations of the EIP may not emit
+ * by listening to said events. Other implementations of the ERC may not emit
  * these events, as it isn't required by the specification.
  */
 abstract contract ERC20 is Context, IERC20, IERC20Metadata, IERC20Errors {
@@ -139,7 +139,7 @@      * @dev See {IERC20-transferFrom}.
      *
      * Emits an {Approval} event indicating the updated allowance. This is not
-     * required by the EIP. See the note at the beginning of {ERC20}.
+     * required by the ERC. See the note at the beginning of {ERC20}.
      *
      * NOTE: Does not update the allowance if the current allowance
      * is the maximum `uint256`.
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/utils/SafeERC20.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-utils-SafeERC20-sol"></a>
```
   (Showing first 25 and last 25 lines of differences)
--- reference+++ local@@ -4,12 +4,12 @@ pragma solidity ^0.8.20;
 import {IERC20} from "../IERC20.sol";
-import {IERC20Permit} from "../extensions/IERC20Permit.sol";
+import {IERC1363} from "../../../interfaces/IERC1363.sol";
 import {Address} from "../../../utils/Address.sol";
 /**
  * @title SafeERC20
- * @dev Wrappers around ERC20 operations that throw on failure (when the token
+ * @dev Wrappers around ERC-20 operations that throw on failure (when the token
  * contract returns false). Tokens that return no value (and instead revert or
  * throw on failure) are also supported, non-reverting calls are assumed to be
  * successful.
@@ -20,7 +20,7 @@     using Address for address;
     /**
-     * @dev An operation with an ERC20 token failed.
+     * @dev An operation with an ERC-20 token failed.
      */
     error SafeERC20FailedOperation(address token);
   ...
+    }
+
+    /**
+     * @dev Performs an {ERC1363} approveAndCall, with a fallback to the simple {ERC20} approve if the target has no
+     * code. This can be used to implement an {ERC721}-like safe transfer that rely on {ERC1363} checks when
+     * targeting contracts.
+     *
+     * NOTE: When the recipient address (`to`) has no code (i.e. is an EOA), this function behaves as {forceApprove}.
+     * Opposedly, when the recipient address (`to`) has code, this function only attempts to call {ERC1363-approveAndCall}
+     * once without retrying, and relies on the returned value to be true.
+     *
+     * Reverts if the returned value is other than `true`.
+     */
+    function approveAndCallRelaxed(IERC1363 token, address to, uint256 value, bytes memory data) internal {
+        if (to.code.length == 0) {
+            forceApprove(token, to, value);
+        } else if (!token.approveAndCall(to, value, data)) {
+            revert SafeERC20FailedOperation(address(token));
+        }
+    }
+
+    /**
      * @dev Imitates a Solidity high-level call (i.e. a regular function call to a contract), relaxing the requirement
      * on the return value: the return value is optional (but if data is returned, it must not be false).
      * @param token The token targeted by the call.
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/extensions/IERC20Permit.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-extensions-IERC20Permit-sol"></a>
```
--- reference+++ local@@ -4,10 +4,10 @@ pragma solidity ^0.8.20;
 /**
- * @dev Interface of the ERC20 Permit extension allowing approvals to be made via signatures, as defined in
- * https://eips.ethereum.org/EIPS/eip-2612[EIP-2612].
+ * @dev Interface of the ERC-20 Permit extension allowing approvals to be made via signatures, as defined in
+ * https://eips.ethereum.org/EIPS/eip-2612[ERC-2612].
  *
- * Adds the {permit} method, which can be used to change an account's ERC20 allowance (see {IERC20-allowance}) by
+ * Adds the {permit} method, which can be used to change an account's ERC-20 allowance (see {IERC20-allowance}) by
  * presenting a message signed by the account. By not relying on {IERC20-approve}, the token holder account doesn't
  * need to send a transaction, and thus is not required to hold Ether at all.
  *
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/extensions/ERC20Permit.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-extensions-ERC20Permit-sol"></a>
```
--- reference+++ local@@ -10,10 +10,10 @@ import {Nonces} from "../../../utils/Nonces.sol";
 /**
- * @dev Implementation of the ERC20 Permit extension allowing approvals to be made via signatures, as defined in
- * https://eips.ethereum.org/EIPS/eip-2612[EIP-2612].
+ * @dev Implementation of the ERC-20 Permit extension allowing approvals to be made via signatures, as defined in
+ * https://eips.ethereum.org/EIPS/eip-2612[ERC-2612].
  *
- * Adds the {permit} method, which can be used to change an account's ERC20 allowance (see {IERC20-allowance}) by
+ * Adds the {permit} method, which can be used to change an account's ERC-20 allowance (see {IERC20-allowance}) by
  * presenting a message signed by the account. By not relying on `{IERC20-approve}`, the token holder account doesn't
  * need to send a transaction, and thus is not required to hold Ether at all.
  */
@@ -34,7 +34,7 @@     /**
      * @dev Initializes the {EIP712} domain separator using the `name` parameter, and setting `version` to `"1"`.
      *
-     * It's a good idea to use the same `name` that is defined as the ERC20 token name.
+     * It's a good idea to use the same `name` that is defined as the ERC-20 token name.
      */
     constructor(string memory name) EIP712(name, "1") {}
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC20/extensions/IERC20Metadata.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC20-extensions-IERC20Metadata-sol"></a>
```
--- reference+++ local@@ -6,7 +6,7 @@ import {IERC20} from "../IERC20.sol";
 /**
- * @dev Interface for the optional metadata functions from the ERC20 standard.
+ * @dev Interface for the optional metadata functions from the ERC-20 standard.
  */
 interface IERC20Metadata is IERC20 {
     /**
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/token/ERC721/IERC721.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-token-ERC721-IERC721-sol"></a>
```
--- reference+++ local@@ -6,7 +6,7 @@ import {IERC165} from "../../utils/introspection/IERC165.sol";
 /**
- * @dev Required interface of an ERC721 compliant contract.
+ * @dev Required interface of an ERC-721 compliant contract.
  */
 interface IERC721 is IERC165 {
     /**
@@ -56,7 +56,7 @@ 
     /**
      * @dev Safely transfers `tokenId` token from `from` to `to`, checking first that contract recipients
-     * are aware of the ERC721 protocol to prevent tokens from being forever locked.
+     * are aware of the ERC-721 protocol to prevent tokens from being forever locked.
      *
      * Requirements:
      *
@@ -75,7 +75,7 @@     /**
      * @dev Transfers `tokenId` token from `from` to `to`.
      *
-     * WARNING: Note that the caller is responsible to confirm that the recipient is capable of receiving ERC721
+     * WARNING: Note that the caller is responsible to confirm that the recipient is capable of receiving ERC-721
      * or else they may be permanently lost. Usage of {safeTransferFrom} prevents loss, though the caller must
      * understand this adds an external call which potentially creates a reentrancy vulnerability.
      *
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Nonces.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-Nonces-sol"></a>
```
   (Showing first 25 and last 25 lines of differences)
--- reference+++ local@@ -2,25 +2,17 @@ // OpenZeppelin Contracts (last updated v5.0.0) (utils/Address.sol)
 pragma solidity ^0.8.20;
+
+import {Errors} from "./Errors.sol";
 /**
  * @dev Collection of functions related to the address type
  */
 library Address {
     /**
-     * @dev The ETH balance of the account is not enough to perform the operation.
-     */
-    error AddressInsufficientBalance(address account);
-
-    /**
      * @dev There's no code at `target` (it is not a contract).
      */
     error AddressEmptyCode(address target);
-
-    /**
-     * @dev A call to an address target failed. The target may have reverted.
   ...
     /**
      * @dev Tool to verify that a low level call was successful, and reverts if it wasn't, either by bubbling the
-     * revert reason or with a default {FailedInnerCall} error.
+     * revert reason or with a default {Errors.FailedCall} error.
      */
     function verifyCallResult(bool success, bytes memory returndata) internal pure returns (bytes memory) {
         if (!success) {
@@ -141,7 +133,7 @@     }
     /**
-     * @dev Reverts with returndata if present. Otherwise reverts with {FailedInnerCall}.
+     * @dev Reverts with returndata if present. Otherwise reverts with {Errors.FailedCall}.
      */
     function _revert(bytes memory returndata) private pure {
         // Look for revert reason and bubble it up if present
@@ -153,7 +145,7 @@                 revert(add(32, returndata), returndata_size)
             }
         } else {
-            revert FailedInnerCall();
+            revert Errors.FailedCall();
         }
     }
 }
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Address.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-Address-sol"></a>
```
--- reference+++ local@@ -12,7 +12,7 @@  *
  * The functions in this library return Slot structs that contain a `value` member that can be used to read or write.
  *
- * Example usage to set ERC1967 implementation slot:
+ * Example usage to set ERC-1967 implementation slot:
  * ```solidity
  * contract ERC1967 {
  *     bytes32 internal constant _IMPLEMENTATION_SLOT = 0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc;
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Context.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-Context-sol"></a>
```
--- reference+++ local@@ -95,7 +95,7 @@     /**
      * @dev Overload of {ECDSA-tryRecover} that receives the `r` and `vs` short-signature fields separately.
      *
-     * See https://eips.ethereum.org/EIPS/eip-2098[EIP-2098 short signatures]
+     * See https://eips.ethereum.org/EIPS/eip-2098[ERC-2098 short signatures]
      */
     function tryRecover(bytes32 hash, bytes32 r, bytes32 vs) internal pure returns (address, RecoverError, bytes32) {
         unchecked {
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/Strings.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-Strings-sol"></a>
```
--- reference+++ local@@ -8,14 +8,14 @@ import {IERC5267} from "../../interfaces/IERC5267.sol";
 /**
- * @dev https://eips.ethereum.org/EIPS/eip-712[EIP 712] is a standard for hashing and signing of typed structured data.
+ * @dev https://eips.ethereum.org/EIPS/eip-712[EIP-712] is a standard for hashing and signing of typed structured data.
  *
  * The encoding scheme specified in the EIP requires a domain separator and a hash of the typed structured data, whose
  * encoding is very generic and therefore its implementation in Solidity is not feasible, thus this contract
  * does not implement the encoding itself. Protocols need to implement the type-specific encoding they need in order to
  * produce the hash of their typed data using a combination of `abi.encode` and `keccak256`.
  *
- * This contract implements the EIP 712 domain separator ({_domainSeparatorV4}) that is used as part of the encoding
+ * This contract implements the EIP-712 domain separator ({_domainSeparatorV4}) that is used as part of the encoding
  * scheme, and the final step of the encoding to obtain the message digest that is then signed via ECDSA
  * ({_hashTypedDataV4}).
  *
@@ -55,7 +55,7 @@      * @dev Initializes the domain separator and parameter caches.
      *
      * The meaning of `name` and `version` is specified in
-     * https://eips.ethereum.org/EIPS/eip-712#definition-of-domainseparator[EIP 712]:
+     * https://eips.ethereum.org/EIPS/eip-712#definition-of-domainseparator[EIP-712]:
      *
      * - `name`: the user readable name of the signing domain, i.e. the name of the DApp or the protocol.
      * - `version`: the current major version of the signing domain.
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/cryptography/ECDSA.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-cryptography-ECDSA-sol"></a>
```
--- reference+++ local@@ -9,12 +9,12 @@  * @dev Signature message hash utilities for producing digests to be consumed by {ECDSA} recovery or signing.
  *
  * The library provides methods for generating a hash of a message that conforms to the
- * https://eips.ethereum.org/EIPS/eip-191[EIP 191] and https://eips.ethereum.org/EIPS/eip-712[EIP 712]
+ * https://eips.ethereum.org/EIPS/eip-191[ERC-191] and https://eips.ethereum.org/EIPS/eip-712[EIP 712]
  * specifications.
  */
 library MessageHashUtils {
     /**
-     * @dev Returns the keccak256 digest of an EIP-191 signed data with version
+     * @dev Returns the keccak256 digest of an ERC-191 signed data with version
      * `0x45` (`personal_sign` messages).
      *
      * The digest is calculated by prefixing a bytes32 `messageHash` with
@@ -37,7 +37,7 @@     }
     /**
-     * @dev Returns the keccak256 digest of an EIP-191 signed data with version
+     * @dev Returns the keccak256 digest of an ERC-191 signed data with version
      * `0x45` (`personal_sign` messages).
      *
      * The digest is calculated by prefixing an arbitrary `message` with
@@ -52,7 +52,7 @@     }
     /**
-     * @dev Returns the keccak256 digest of an EIP-191 signed data with version
+     * @dev Returns the keccak256 digest of an ERC-191 signed data with version
      * `0x00` (data with intended validator).
      *
      * The digest is calculated by prefixing an arbitrary `data` with `"\x19\x00"` and the intended
@@ -65,7 +65,7 @@     }
     /**
-     * @dev Returns the keccak256 digest of an EIP-712 typed data (EIP-191 version `0x01`).
+     * @dev Returns the keccak256 digest of an EIP-712 typed data (ERC-191 version `0x01`).
      *
      * The digest is calculated from a `domainSeparator` and a `structHash`, by prefixing them with
      * `\x19\x01` and hashing the result. It corresponds to the hash signed by the
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/cryptography/EIP712.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-cryptography-EIP712-sol"></a>
```
--- reference+++ local@@ -4,8 +4,8 @@ pragma solidity ^0.8.20;
 /**
- * @dev Interface of the ERC165 standard, as defined in the
- * https://eips.ethereum.org/EIPS/eip-165[EIP].
+ * @dev Interface of the ERC-165 standard, as defined in the
+ * https://eips.ethereum.org/EIPS/eip-165[ERC].
  *
  * Implementers can declare support of contract interfaces, which can then be
  * queried by others ({ERC165Checker}).
@@ -16,7 +16,7 @@     /**
      * @dev Returns true if this contract implements the interface defined by
      * `interfaceId`. See the corresponding
-     * https://eips.ethereum.org/EIPS/eip-165#how-interfaces-are-identified[EIP section]
+     * https://eips.ethereum.org/EIPS/eip-165#how-interfaces-are-identified[ERC section]
      * to learn more about how these ids are created.
      *
      * This function call must use less than 30 000 gas.
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/cryptography/MessageHashUtils.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-cryptography-MessageHashUtils-sol"></a>
```
--- reference+++ local@@ -36,8 +36,15 @@      */
     function abs(int256 n) internal pure returns (uint256) {
         unchecked {
-            // must be unchecked in order to support `n = type(int256).min`
-            return uint256(n >= 0 ? n : -n);
+            // Formula from the "Bit Twiddling Hacks" by Sean Eron Anderson.
+            // Since `n` is a signed integer, the generated bytecode will use the SAR opcode to perform the right shift,
+            // taking advantage of the most significant (or "sign" bit) in two's complement representation.
+            // This opcode adds new most significant bits set to the value of the previous most significant bit. As a result,
+            // the mask will either be `bytes(0)` (if n is positive) or `~bytes32(0)` (if n is negative).
+            int256 mask = n >> 255;
+
+            // A `bytes(0)` mask leaves the input unchanged, while a `~bytes32(0)` mask complements it.
+            return uint256((n + mask) ^ mask);
         }
     }
 }
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/introspection/IERC165.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-introspection-IERC165-sol"></a>
```
   (Showing first 25 and last 25 lines of differences)
--- reference+++ local@@ -2,16 +2,14 @@ // OpenZeppelin Contracts (last updated v5.0.0) (utils/math/Math.sol)
 pragma solidity ^0.8.20;
+
+import {Panic} from "../Panic.sol";
+import {SafeCast} from "./SafeCast.sol";
 /**
  * @dev Standard math utilities missing in the Solidity language.
  */
 library Math {
-    /**
-     * @dev Muldiv operation overflow.
-     */
-    error MathOverflowedMulDiv();
-
     enum Rounding {
         Floor, // Toward negative infinity
         Ceil, // Toward positive infinity
@@ -20,9 +18,9 @@     }
   ...
+            isGt = SafeCast.toUint(value > (1 << 64) - 1);
+            value >>= isGt * 64;
+            result += isGt * 8;
+
+            isGt = SafeCast.toUint(value > (1 << 32) - 1);
+            value >>= isGt * 32;
+            result += isGt * 4;
+
+            isGt = SafeCast.toUint(value > (1 << 16) - 1);
+            value >>= isGt * 16;
+            result += isGt * 2;
+
+            result += SafeCast.toUint(value > (1 << 8) - 1);
         }
         return result;
     }
@@ -402,7 +643,7 @@     function log256(uint256 value, Rounding rounding) internal pure returns (uint256) {
         unchecked {
             uint256 result = log256(value);
-            return result + (unsignedRoundsUp(rounding) && 1 << (result << 3) < value ? 1 : 0);
+            return result + SafeCast.toUint(unsignedRoundsUp(rounding) && 1 << (result << 3) < value);
         }
     }
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/math/SignedMath.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-math-SignedMath-sol"></a>
```
--- reference+++ local@@ -5,7 +5,7 @@ pragma solidity ^0.8.20;
 /**
- * @dev Wrappers over Solidity's uintXX/intXX casting operators with added overflow
+ * @dev Wrappers over Solidity's uintXX/intXX/bool casting operators with added overflow
  * checks.
  *
  * Downcasting from uint256/int256 in Solidity does not revert on overflow. This can
@@ -1150,4 +1150,14 @@         }
         return int256(value);
     }
+
+    /**
+     * @dev Cast a boolean (false or true) to a uint256 (0 or 1) with no jump.
+     */
+    function toUint(bool b) internal pure returns (uint256 u) {
+        /// @solidity memory-safe-assembly
+        assembly {
+            u := iszero(iszero(b))
+        }
+    }
 }
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/utils/math/SafeCast.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-utils-math-SafeCast-sol"></a>
```
--- reference+++ local@@ -3,8 +3,8 @@ pragma solidity ^0.8.20;
 /**
- * @dev Standard ERC20 Errors
- * Interface of the https://eips.ethereum.org/EIPS/eip-6093[ERC-6093] custom errors for ERC20 tokens.
+ * @dev Standard ERC-20 Errors
+ * Interface of the https://eips.ethereum.org/EIPS/eip-6093[ERC-6093] custom errors for ERC-20 tokens.
  */
 interface IERC20Errors {
     /**
@@ -49,12 +49,12 @@ }
 /**
- * @dev Standard ERC721 Errors
- * Interface of the https://eips.ethereum.org/EIPS/eip-6093[ERC-6093] custom errors for ERC721 tokens.
+ * @dev Standard ERC-721 Errors
+ * Interface of the https://eips.ethereum.org/EIPS/eip-6093[ERC-6093] custom errors for ERC-721 tokens.
  */
 interface IERC721Errors {
     /**
-     * @dev Indicates that an address can't be an owner. For example, `address(0)` is a forbidden owner in EIP-20.
+     * @dev Indicates that an address can't be an owner. For example, `address(0)` is a forbidden owner in ERC-20.
      * Used in balance queries.
      * @param owner Address of the current owner of a token.
      */
@@ -107,8 +107,8 @@ }
 /**
- * @dev Standard ERC1155 Errors
- * Interface of the https://eips.ethereum.org/EIPS/eip-6093[ERC-6093] custom errors for ERC1155 tokens.
+ * @dev Standard ERC-1155 Errors
+ * Interface of the https://eips.ethereum.org/EIPS/eip-6093[ERC-6093] custom errors for ERC-1155 tokens.
  */
 interface IERC1155Errors {
     /**
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/draft-IERC6093.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-draft-IERC6093-sol"></a>
```
   (Showing first 25 and last 25 lines of differences)
--- reference+++ local@@ -7,13 +7,13 @@ import {IERC165} from "./IERC165.sol";
 /**
- * @dev Interface of an ERC1363 compliant contract, as defined in the
- * https://eips.ethereum.org/EIPS/eip-1363[EIP].
+ * @title IERC1363
+ * @dev Interface of the ERC-1363 standard as defined in the https://eips.ethereum.org/EIPS/eip-1363[ERC-1363].
  *
- * Defines a interface for ERC20 tokens that supports executing recipient
- * code after `transfer` or `transferFrom`, or spender code after `approve`.
+ * Defines an extension interface for ERC-20 tokens that supports executing code on a recipient contract
+ * after `transfer` or `transferFrom`, or code on a spender contract after `approve`, in a single transaction.
  */
-interface IERC1363 is IERC165, IERC20 {
+interface IERC1363 is IERC20, IERC165 {
     /*
      * Note: the ERC-165 identifier for this interface is 0xb0202a11.
      * 0xb0202a11 ===
@@ -26,55 +26,61 @@      */
     /**
   ...
+     * @dev Sets a `value` amount of tokens as the allowance of `spender` over the
+     * caller's tokens and then calls {IERC1363Spender-onApprovalReceived} on `spender`.
+     * @param spender The address which will spend the funds.
+     * @param value The amount of tokens to be spent.
+     * @return A boolean value indicating whether the operation succeeded unless throwing.
      */
-    function approveAndCall(address spender, uint256 amount) external returns (bool);
+    function approveAndCall(address spender, uint256 value) external returns (bool);
     /**
-     * @dev Approve the passed address to spend the specified amount of tokens on behalf of msg.sender
-     * and then call `onApprovalReceived` on spender.
-     * @param spender address The address which will spend the funds
-     * @param amount uint256 The amount of tokens to be spent
-     * @param data bytes Additional data with no specified format, sent in call to `spender`
+     * @dev Sets a `value` amount of tokens as the allowance of `spender` over the
+     * caller's tokens and then calls {IERC1363Spender-onApprovalReceived} on `spender`.
+     * @param spender The address which will spend the funds.
+     * @param value The amount of tokens to be spent.
+     * @param data Additional data with no specified format, sent in call to `spender`.
+     * @return A boolean value indicating whether the operation succeeded unless throwing.
      */
-    function approveAndCall(address spender, uint256 amount, bytes memory data) external returns (bool);
+    function approveAndCall(address spender, uint256 value, bytes calldata data) external returns (bool);
 }
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC1363.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-IERC1363-sol"></a>
```
--- reference+++ local@@ -7,7 +7,7 @@ import {IERC20Metadata} from "../token/ERC20/extensions/IERC20Metadata.sol";
 /**
- * @dev Interface of the ERC4626 "Tokenized Vault Standard", as defined in
+ * @dev Interface of the ERC-4626 "Tokenized Vault Standard", as defined in
  * https://eips.ethereum.org/EIPS/eip-4626[ERC-4626].
  */
 interface IERC4626 is IERC20, IERC20Metadata {
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC4626.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-IERC4626-sol"></a>
```
--- reference+++ local@@ -24,13 +24,8 @@  *
  * We have followed general OpenZeppelin Contracts guidelines: functions revert
  * instead returning `false` on failure. This behavior is nonetheless
- * conventional and does not conflict with the expectations of ERC20
+ * conventional and does not conflict with the expectations of ERC-20
  * applications.
- *
- * Additionally, an {Approval} event is emitted on calls to {transferFrom}.
- * This allows applications to reconstruct the allowance for all accounts just
- * by listening to said events. Other implementations of the EIP may not emit
- * these events, as it isn't required by the specification.
  */
 abstract contract ERC20Upgradeable is Initializable, ContextUpgradeable, IERC20, IERC20Metadata, IERC20Errors {
     /// @custom:storage-location erc7201:openzeppelin.storage.ERC20
@@ -161,8 +156,8 @@     /**
      * @dev See {IERC20-transferFrom}.
      *
-     * Emits an {Approval} event indicating the updated allowance. This is not
-     * required by the EIP. See the note at the beginning of {ERC20}.
+     * Skips emitting an {Approval} event indicating an allowance update. This is not
+     * required by the ERC. See {xref-ERC20-_approve-address-address-uint256-bool-}[_approve].
      *
      * NOTE: Does not update the allowance if the current allowance
      * is the maximum `uint256`.
@@ -297,7 +292,8 @@      *
      * Anyone who wishes to continue emitting `Approval` events on the`transferFrom` operation can force the flag to
      * true using the following override:
-     * ```
+     *
+     * ```solidity
      * function _approve(address owner, address spender, uint256 value, bool) internal virtual override {
      *     super._approve(owner, spender, value, true);
      * }
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-5/contracts/interfaces/IERC165.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-5-contracts-interfaces-IERC165-sol"></a>
```
--- reference+++ local@@ -11,10 +11,10 @@ import {Initializable} from "../../../proxy/utils/Initializable.sol";
 /**
- * @dev Implementation of the ERC20 Permit extension allowing approvals to be made via signatures, as defined in
- * https://eips.ethereum.org/EIPS/eip-2612[EIP-2612].
+ * @dev Implementation of the ERC-20 Permit extension allowing approvals to be made via signatures, as defined in
+ * https://eips.ethereum.org/EIPS/eip-2612[ERC-2612].
  *
- * Adds the {permit} method, which can be used to change an account's ERC20 allowance (see {IERC20-allowance}) by
+ * Adds the {permit} method, which can be used to change an account's ERC-20 allowance (see {IERC20-allowance}) by
  * presenting a message signed by the account. By not relying on `{IERC20-approve}`, the token holder account doesn't
  * need to send a transaction, and thus is not required to hold Ether at all.
  */
@@ -35,7 +35,7 @@     /**
      * @dev Initializes the {EIP712} domain separator using the `name` parameter, and setting `version` to `"1"`.
      *
-     * It's a good idea to use the same `name` that is defined as the ERC20 token name.
+     * It's a good idea to use the same `name` that is defined as the ERC-20 token name.
      */
     function __ERC20Permit_init(string memory name) internal onlyInitializing {
         __EIP712_init_unchained(name, "1");
```

### Differences for sourcecodes/Silo_0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7/gitmodules/openzeppelin-contracts-upgradeable-5/contracts/utils/ContextUpgradeable.sol <a id="differences-for-sourcecodes-Silo-0xdb81e17b5ce19e9b2f64b378f98d88e4ca6726e7-gitmodules-openzeppelin-contracts-upgradeable-5-contracts-utils-ContextUpgradeable-sol"></a>
```
--- reference+++ local@@ -8,14 +8,14 @@ import {Initializable} from "../../proxy/utils/Initializable.sol";
 /**
- * @dev https://eips.ethereum.org/EIPS/eip-712[EIP 712] is a standard for hashing and signing of typed structured data.
+ * @dev https://eips.ethereum.org/EIPS/eip-712[EIP-712] is a standard for hashing and signing of typed structured data.
  *
  * The encoding scheme specified in the EIP requires a domain separator and a hash of the typed structured data, whose
  * encoding is very generic and therefore its implementation in Solidity is not feasible, thus this contract
  * does not implement the encoding itself. Protocols need to implement the type-specific encoding they need in order to
  * produce the hash of their typed data using a combination of `abi.encode` and `keccak256`.
  *
- * This contract implements the EIP 712 domain separator ({_domainSeparatorV4}) that is used as part of the encoding
+ * This contract implements the EIP-712 domain separator ({_domainSeparatorV4}) that is used as part of the encoding
  * scheme, and the final step of the encoding to obtain the message digest that is then signed via ECDSA
  * ({_hashTypedDataV4}).
  *
@@ -57,7 +57,7 @@      * @dev Initializes the domain separator and parameter caches.
      *
      * The meaning of `name` and `version` is specified in
-     * https://eips.ethereum.org/EIPS/eip-712#definition-of-domainseparator[EIP 712]:
+     * https://eips.ethereum.org/EIPS/eip-712#definition-of-domainseparator[EIP-712]:
      *
      * - `name`: the user readable name of the signing domain, i.e. the name of the DApp or the protocol.
      * - `version`: the current major version of the signing domain.
```
